from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import CommentForm, TicketForm
from .models import Category, Priority, Status, Ticket, TicketHistory


def visible_tickets_for(user) -> QuerySet[Ticket]:
    """Lọc queryset Ticket theo vai trò ở tầng dữ liệu để chống IDOR."""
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


class TicketQuerysetMixin:
    def get_queryset(self) -> QuerySet[Ticket]:
        return visible_tickets_for(self.request.user)


class TicketListView(LoginRequiredMixin, TicketQuerysetMixin, ListView):
    template_name = "tickets/ticket_list.html"
    context_object_name = "tickets"
    paginate_by = 20

    def get_queryset(self) -> QuerySet[Ticket]:
        qs = super().get_queryset()
        if status_name := self.request.GET.get("status"):
            qs = qs.filter(status__name=status_name)
        if priority_id := self.request.GET.get("priority"):
            qs = qs.filter(priority_id=priority_id)
        if category_id := self.request.GET.get("category"):
            qs = qs.filter(category_id=category_id)
        if q := self.request.GET.get("q"):
            qs = qs.filter(title__icontains=q.strip())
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
                "attachments",
                "histories__changed_by",
            )
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = CommentForm()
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
        messages.success(self.request, f"Đã tạo thành công Ticket #{self.object.pk}.")
        return response


class TicketUpdateView(LoginRequiredMixin, TicketQuerysetMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def get_success_url(self) -> str:
        return str(reverse_lazy("tickets:detail", kwargs={"pk": self.object.pk}))

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"Đã cập nhật Ticket #{self.object.pk}.")
        return response


class TicketDeleteView(LoginRequiredMixin, UserPassesTestMixin, TicketQuerysetMixin, DeleteView):
    model = Ticket
    template_name = "tickets/ticket_confirm_delete.html"
    success_url = reverse_lazy("tickets:list")

    def test_func(self) -> bool:
        return self.request.user.is_superuser or self.request.user.is_manager


@login_required
@require_POST
def add_comment(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(visible_tickets_for(request.user), pk=pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.ticket = ticket
        comment.user = request.user
        comment.save()
        messages.success(request, "Đã thêm bình luận.")
    else:
        messages.error(request, "Nội dung bình luận không hợp lệ.")
    return redirect("tickets:detail", pk=ticket.pk)
