from django.conf import settings
from django.shortcuts import get_object_or_404
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.models import User
from apps.tickets.models import Category, Priority, Status, Ticket, TicketHistory
from apps.tickets.services import (
    AttachmentValidationError,
    InvalidAssigneeError,
    TicketClosedError,
    assign_ticket,
    change_ticket_status,
    create_ticket_attachment,
    get_dashboard_stats,
    invalidate_dashboard_stats,
)
from apps.tickets.tasks import export_tickets_excel_task
from apps.tickets.views import visible_tickets_for

from .filters import TicketFilter
from .permissions import IsManager, IsStaffOrOwnerReadOnly, IsStaffRole
from .serializers import (
    AttachmentSerializer,
    AttachmentUploadSerializer,
    CategorySerializer,
    CommentSerializer,
    PrioritySerializer,
    ReportExportRequestSerializer,
    StatusSerializer,
    TicketAssignSerializer,
    TicketHistorySerializer,
    TicketSerializer,
    UserMeSerializer,
)


class MeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=UserMeSerializer, summary="Lấy thông tin tài khoản hiện tại")
    def get(self, request):
        return Response(UserMeSerializer(request.user).data)


class DashboardStatsAPIView(APIView):
    permission_classes = [IsStaffRole]

    @extend_schema(
        responses={200: OpenApiTypes.OBJECT},
        summary="Lấy chỉ số thống kê Dashboard & SLA",
    )
    def get(self, request):
        return Response(get_dashboard_stats())


class ReportExportAPIView(APIView):
    permission_classes = [IsManager]

    @extend_schema(
        request=ReportExportRequestSerializer,
        responses={202: OpenApiTypes.OBJECT},
        summary="Kích hoạt tác vụ nền Celery xuất báo cáo Excel (.xlsx)",
    )
    def post(self, request):
        ser = ReportExportRequestSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        status_filter = ser.validated_data.get("status", "")
        result = export_tickets_excel_task.delay(status_filter=status_filter)
        payload = {"status": "queued", "task_id": str(result.id)}
        if result.ready() and isinstance(result.result, str):
            payload["download_url"] = f"{settings.MEDIA_URL}{result.result}"
        return Response(payload, status=status.HTTP_202_ACCEPTED)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = None


class PriorityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Priority.objects.all()
    serializer_class = PrioritySerializer
    pagination_class = None


class StatusViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    pagination_class = None


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.none()
    serializer_class = TicketSerializer
    permission_classes = [IsStaffOrOwnerReadOnly]
    filterset_class = TicketFilter
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at", "priority__level"]
    ordering = ["-created_at"]

    def get_queryset(self):
        return visible_tickets_for(self.request.user)

    def perform_create(self, serializer) -> None:
        default_status, _ = Status.objects.get_or_create(
            name=Status.NEW,
            defaults={"description": "Mới tạo"},
        )
        ticket = serializer.save(created_by=self.request.user, status=default_status)
        TicketHistory.objects.create(
            ticket=ticket,
            changed_by=self.request.user,
            action="created",
            field_name="status",
            old_value="",
            new_value=default_status.name,
        )
        invalidate_dashboard_stats()

    def perform_destroy(self, instance) -> None:
        super().perform_destroy(instance)
        invalidate_dashboard_stats()

    def update(self, request, *args, **kwargs):
        ticket = self.get_object()
        if ticket.status.name == Status.CLOSED:
            return Response(
                {"detail": "Ticket đã đóng, không thể chỉnh sửa.", "code": "ticket_closed"},
                status=status.HTTP_409_CONFLICT,
            )
        return super().update(request, *args, **kwargs)

    @extend_schema(
        request=TicketAssignSerializer,
        responses={200: TicketSerializer},
        summary="Gán nhân viên hỗ trợ xử lý Ticket (chỉ Manager)",
    )
    @action(detail=True, methods=["post"], permission_classes=[IsManager])
    def assign(self, request, pk=None):
        ticket = self.get_object()
        input_ser = TicketAssignSerializer(data=request.data)
        input_ser.is_valid(raise_exception=True)
        agent = get_object_or_404(User, pk=input_ser.validated_data["agent_id"])

        try:
            updated = assign_ticket(ticket_id=ticket.pk, agent=agent, actor=request.user)
        except InvalidAssigneeError as exc:
            return Response(
                {"detail": str(exc), "code": "invalid_assignee"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except TicketClosedError as exc:
            return Response(
                {"detail": str(exc), "code": "ticket_closed"},
                status=status.HTTP_409_CONFLICT,
            )
        return Response(self.get_serializer(updated).data)

    @extend_schema(
        request=None,
        responses={200: TicketSerializer},
        summary="Đóng Ticket (chỉ Manager)",
    )
    @action(detail=True, methods=["post"], permission_classes=[IsManager])
    def close(self, request, pk=None):
        ticket = self.get_object()
        Status.objects.get_or_create(name=Status.CLOSED, defaults={"description": "Đã đóng"})
        try:
            updated = change_ticket_status(
                ticket_id=ticket.pk,
                new_status_name=Status.CLOSED,
                actor=request.user,
            )
        except TicketClosedError as exc:
            return Response(
                {"detail": str(exc), "code": "ticket_closed"},
                status=status.HTTP_409_CONFLICT,
            )
        return Response(self.get_serializer(updated).data)

    @extend_schema(
        request=CommentSerializer,
        responses=CommentSerializer,
        summary="Danh sách hoặc thêm bình luận mới cho Ticket",
    )
    @action(detail=True, methods=["get", "post"], url_path="comments")
    def comments(self, request, pk=None):
        ticket = self.get_object()
        if request.method == "GET":
            qs = ticket.comments.select_related("user")
            return Response(CommentSerializer(qs, many=True).data)

        ser = CommentSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        ser.save(ticket=ticket, user=request.user)
        return Response(ser.data, status=status.HTTP_201_CREATED)

    @extend_schema(
        responses=TicketHistorySerializer(many=True),
        summary="Xem lịch sử thay đổi của Ticket",
    )
    @action(detail=True, methods=["get"], url_path="histories")
    def histories(self, request, pk=None):
        ticket = self.get_object()
        qs = ticket.histories.select_related("changed_by")
        return Response(TicketHistorySerializer(qs, many=True).data)

    @extend_schema(
        request=AttachmentUploadSerializer,
        responses=AttachmentSerializer,
        summary="Danh sách hoặc tải lên tệp đính kèm (<= 5 MB: png, jpg, pdf, docx)",
    )
    @action(
        detail=True,
        methods=["get", "post"],
        url_path="attachments",
        parser_classes=[MultiPartParser, FormParser, JSONParser],
    )
    def attachments(self, request, pk=None):
        ticket = self.get_object()
        if request.method == "GET":
            qs = ticket.attachments.select_related("uploaded_by")
            return Response(AttachmentSerializer(qs, many=True).data)

        upload_ser = AttachmentUploadSerializer(data=request.data)
        upload_ser.is_valid(raise_exception=True)
        try:
            att = create_ticket_attachment(
                ticket=ticket,
                uploaded_file=upload_ser.validated_data["file"],
                actor=request.user,
            )
        except AttachmentValidationError as exc:
            return Response(
                {"detail": str(exc), "code": "invalid_attachment"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except TicketClosedError as exc:
            return Response(
                {"detail": str(exc), "code": "ticket_closed"},
                status=status.HTTP_409_CONFLICT,
            )
        return Response(AttachmentSerializer(att).data, status=status.HTTP_201_CREATED)
