from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Q, QuerySet
from django.http import FileResponse, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from apps.accounts.models import Role, User

from .forms import CommentForm, TicketForm
from .models import Category, Priority, Status, Ticket, TicketHistory
from .services import (
    AttachmentValidationError,
    InvalidAssigneeError,
    TicketClosedError,
    assign_ticket,
    change_ticket_status,
    create_ticket_attachment,
    get_dashboard_stats,
    invalidate_dashboard_stats,
)
from .tasks import export_tickets_excel_task


def is_htmx(request: HttpRequest) -> bool:
    """Kiểm tra request có được gửi từ HTMX hay không."""
    return request.headers.get("HX-Request") == "true"


def visible_tickets_for(user) -> QuerySet[Ticket]:
    """Lọc queryset Ticket theo vai trò ở tầng dữ liệu để chống IDOR."""
    if not getattr(user, "is_authenticated", False):
        return Ticket.objects.none()
    qs = Ticket.objects.select_related(
        "category",
        "priority",
        "status",
        "created_by",
        "assignee",
    )
    if not user.is_superuser and user.is_customer:
        qs = qs.filter(created_by=user)
    return qs


def _get_workflow_context(ticket_pk: int, *, is_htmx_oob: bool = False) -> dict[str, object]:
    """Tải lại Ticket và danh mục điều phối để render partial HTMX không tải lại trang."""
    refreshed_ticket = (
        Ticket.objects.select_related(
            "category",
            "priority",
            "status",
            "created_by",
            "assignee",
        )
        .prefetch_related("histories__changed_by")
        .get(pk=ticket_pk)
    )
    available_agents = User.objects.filter(
        role__name__in=[Role.AGENT, Role.MANAGER],
        is_active=True,
    ).select_related("role")
    return {
        "ticket": refreshed_ticket,
        "available_agents": available_agents,
        "available_statuses": Status.objects.all(),
        "is_htmx_oob": is_htmx_oob,
    }


class TicketQuerysetMixin:
    request: HttpRequest

    def get_queryset(self) -> QuerySet[Ticket]:
        return visible_tickets_for(self.request.user)


class TicketListView(LoginRequiredMixin, TicketQuerysetMixin, ListView):
    template_name = "tickets/ticket_list.html"
    context_object_name = "tickets"
    paginate_by = 20

    def get_template_names(self) -> list[str]:
        if is_htmx(self.request):
            return ["tickets/_table.html"]
        return [self.template_name]

    def get_queryset(self) -> QuerySet[Ticket]:
        qs = super().get_queryset()
        if status_name := self.request.GET.get("status"):
            qs = qs.filter(status__name=status_name)
        if priority_id := self.request.GET.get("priority"):
            qs = qs.filter(priority_id=priority_id)
        if category_id := self.request.GET.get("category"):
            qs = qs.filter(category_id=category_id)
        if q := self.request.GET.get("q"):
            term = q.strip()
            if term:
                qs = qs.filter(Q(title__icontains=term) | Q(description__icontains=term))
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["statuses"] = Status.objects.all()
        context["priorities"] = Priority.objects.all()
        context["categories"] = Category.objects.all()
        context["selected_status"] = self.request.GET.get("status", "")
        context["selected_priority"] = self.request.GET.get("priority", "")
        context["selected_category"] = self.request.GET.get("category", "")
        context["search_query"] = self.request.GET.get("q", "")
        return context


class TicketDetailView(LoginRequiredMixin, TicketQuerysetMixin, DetailView):
    template_name = "tickets/ticket_detail.html"
    context_object_name = "ticket"

    def get_queryset(self) -> QuerySet[Ticket]:
        return (
            super()
            .get_queryset()
            .prefetch_related(
                "comments__user",
                "attachments__uploaded_by",
                "histories__changed_by",
            )
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = CommentForm()
        context["available_agents"] = User.objects.filter(
            role__name__in=[Role.AGENT, Role.MANAGER],
            is_active=True,
        ).select_related("role")
        context["available_statuses"] = Status.objects.all()
        return context


class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"
    success_url = reverse_lazy("tickets:list")

    def form_valid(self, form):
        default_status, _ = Status.objects.get_or_create(
            name=Status.NEW,
            defaults={"description": "Ticket mới tạo"},
        )
        form.instance.created_by = self.request.user
        form.instance.status = default_status
        response = super().form_valid(form)
        TicketHistory.objects.create(
            ticket=self.object,
            changed_by=self.request.user,
            action="created",
            field_name="status",
            old_value="",
            new_value=default_status.name,
        )
        invalidate_dashboard_stats()
        messages.success(self.request, f"Đã tạo thành công Ticket #{self.object.pk}.")
        return response


class TicketUpdateView(LoginRequiredMixin, TicketQuerysetMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def get_success_url(self) -> str:
        return str(reverse_lazy("tickets:detail", kwargs={"pk": self.object.pk}))

    def form_valid(self, form):
        if self.object.status.name == Status.CLOSED:
            messages.error(self.request, "Ticket đã đóng, không thể chỉnh sửa.")
            return redirect("tickets:detail", pk=self.object.pk)
        response = super().form_valid(form)
        messages.success(self.request, f"Đã cập nhật Ticket #{self.object.pk}.")
        return response


class TicketDeleteView(LoginRequiredMixin, UserPassesTestMixin, TicketQuerysetMixin, DeleteView):
    model = Ticket
    template_name = "tickets/ticket_confirm_delete.html"
    success_url = reverse_lazy("tickets:list")

    def test_func(self) -> bool:
        return self.request.user.is_superuser or self.request.user.is_manager

    def form_valid(self, form):
        response = super().form_valid(form)
        invalidate_dashboard_stats()
        return response


class DashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = "tickets/dashboard.html"

    def test_func(self) -> bool:
        user = self.request.user
        return user.is_superuser or user.is_manager or user.is_agent

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["stats"] = get_dashboard_stats()
        return context


@login_required
@require_POST
def assign_ticket_view(request: HttpRequest, pk: int) -> HttpResponse:
    if not (request.user.is_superuser or request.user.is_manager):
        raise PermissionDenied("Chỉ quản lý mới có quyền phân công ticket.")

    ticket = get_object_or_404(Ticket, pk=pk)
    agent = get_object_or_404(User, pk=request.POST.get("agent_id"))
    try:
        assign_ticket(ticket_id=ticket.pk, agent=agent, actor=request.user)
        messages.success(request, f"Đã phân công Ticket #{ticket.pk} cho {agent}.")
    except (TicketClosedError, InvalidAssigneeError) as exc:
        messages.error(request, str(exc))

    if is_htmx(request):
        ctx = _get_workflow_context(ticket.pk, is_htmx_oob=True)
        return render(request, "tickets/_detail_workflow.html", ctx)
    return redirect("tickets:detail", pk=ticket.pk)


@login_required
@require_POST
def change_status_view(request: HttpRequest, pk: int) -> HttpResponse:
    if request.user.is_customer and not request.user.is_superuser:
        raise PermissionDenied("Khách hàng không có quyền chuyển trạng thái xử lý.")

    new_status_name = request.POST.get("status", "")
    if new_status_name == Status.CLOSED and not (
        request.user.is_superuser or request.user.is_manager
    ):
        raise PermissionDenied("Chỉ quản lý mới có quyền đóng ticket.")

    ticket = get_object_or_404(Ticket, pk=pk)
    try:
        change_ticket_status(
            ticket_id=ticket.pk,
            new_status_name=new_status_name,
            actor=request.user,
        )
        messages.success(
            request,
            f"Đã chuyển trạng thái Ticket #{ticket.pk} sang {new_status_name}.",
        )
    except (TicketClosedError, Status.DoesNotExist) as exc:
        messages.error(request, str(exc))

    if is_htmx(request):
        ctx = _get_workflow_context(ticket.pk, is_htmx_oob=True)
        return render(request, "tickets/_detail_workflow.html", ctx)
    return redirect("tickets:detail", pk=ticket.pk)


@login_required
@require_POST
def add_comment(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(
        visible_tickets_for(request.user).prefetch_related("comments__user"),
        pk=pk,
    )
    if ticket.status.name == Status.CLOSED:
        messages.error(request, "Ticket đã đóng, không thể thêm bình luận mới.")
        if is_htmx(request):
            return render(
                request,
                "tickets/_comments_panel.html",
                {"ticket": ticket, "comment_form": CommentForm(), "is_htmx_oob": True},
            )
        return redirect("tickets:detail", pk=ticket.pk)

    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.ticket = ticket
        comment.user = request.user
        comment.save()
        messages.success(request, "Đã thêm bình luận.")
        bound_or_clean_form = CommentForm()
    else:
        messages.error(request, "Nội dung bình luận không hợp lệ.")
        bound_or_clean_form = form

    if is_htmx(request):
        refreshed_ticket = (
            visible_tickets_for(request.user).prefetch_related("comments__user").get(pk=ticket.pk)
        )
        return render(
            request,
            "tickets/_comments_panel.html",
            {
                "ticket": refreshed_ticket,
                "comment_form": bound_or_clean_form,
                "is_htmx_oob": True,
            },
        )
    return redirect("tickets:detail", pk=ticket.pk)


@login_required
@require_POST
def upload_attachment_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(visible_tickets_for(request.user), pk=pk)
    uploaded_file = request.FILES.get("file")
    if uploaded_file is None:
        messages.error(request, "Vui lòng chọn một tệp để tải lên.")
        return redirect("tickets:detail", pk=ticket.pk)

    try:
        create_ticket_attachment(
            ticket=ticket,
            uploaded_file=uploaded_file,
            actor=request.user,
        )
        messages.success(request, f"Đã đính kèm tệp '{uploaded_file.name}'.")
    except (AttachmentValidationError, TicketClosedError) as exc:
        messages.error(request, str(exc))
    return redirect("tickets:detail", pk=ticket.pk)


@login_required
def export_excel_view(request: HttpRequest) -> HttpResponse:
    if not (request.user.is_superuser or request.user.is_manager):
        raise PermissionDenied("Chỉ quản lý mới có quyền xuất báo cáo Excel.")

    status_filter = request.GET.get("status", "")
    rel_path = export_tickets_excel_task(status_filter=status_filter)
    full_path = Path(settings.MEDIA_ROOT) / rel_path
    return FileResponse(
        full_path.open("rb"),
        as_attachment=True,
        filename=full_path.name,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
