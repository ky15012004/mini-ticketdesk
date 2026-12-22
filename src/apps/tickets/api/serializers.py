from rest_framework import serializers

from apps.accounts.models import User
from apps.tickets.models import (
    Attachment,
    Category,
    Comment,
    Priority,
    Status,
    Ticket,
    TicketHistory,
)


class UserMeSerializer(serializers.ModelSerializer):
    role = serializers.CharField(source="role_name", read_only=True)
    department = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "username", "full_name", "email", "role", "department"]
        read_only_fields = fields

    def get_department(self, obj: User) -> str:
        return obj.department.name if obj.department_id else ""


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]


class PrioritySerializer(serializers.ModelSerializer):
    class Meta:
        model = Priority
        fields = ["id", "name", "level", "description"]


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ["id", "name", "description"]


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="user.username", read_only=True)
    author_name = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ["id", "ticket", "author", "author_name", "content", "created_at"]
        read_only_fields = ["id", "ticket", "author", "author_name", "created_at"]

    def get_author_name(self, obj: Comment) -> str:
        return str(obj.user)

    def validate_content(self, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise serializers.ValidationError("Nội dung bình luận không được để trống.")
        return cleaned


class TicketHistorySerializer(serializers.ModelSerializer):
    changed_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = TicketHistory
        fields = [
            "id",
            "action",
            "field_name",
            "old_value",
            "new_value",
            "changed_by",
            "created_at",
        ]


class TicketAssignSerializer(serializers.Serializer):
    agent_id = serializers.IntegerField(min_value=1, help_text="ID của nhân viên hỗ trợ được gán")


class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.CharField(
        source="uploaded_by.username",
        read_only=True,
        default=None,
    )
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Attachment
        fields = [
            "id",
            "ticket",
            "file_name",
            "file_url",
            "file_type",
            "file_size",
            "uploaded_by",
            "created_at",
        ]
        read_only_fields = fields

    def get_file_url(self, obj: Attachment) -> str:
        return obj.file_path.url if obj.file_path else ""


class AttachmentUploadSerializer(serializers.Serializer):
    file = serializers.FileField()


class ReportExportRequestSerializer(serializers.Serializer):
    status = serializers.CharField(required=False, allow_blank=True, default="")


class TicketSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source="created_by.username", read_only=True)
    assignee = serializers.CharField(
        source="assignee.username",
        read_only=True,
        allow_null=True,
    )
    status = serializers.CharField(source="status.name", read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)
    priority_name = serializers.CharField(source="priority.name", read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id",
            "title",
            "description",
            "status",
            "category",
            "category_name",
            "priority",
            "priority_name",
            "created_by",
            "assignee",
            "created_at",
            "updated_at",
            "resolved_at",
            "closed_at",
        ]
        read_only_fields = [
            "id",
            "status",
            "created_by",
            "assignee",
            "created_at",
            "updated_at",
            "resolved_at",
            "closed_at",
        ]

    def validate_title(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 5:
            raise serializers.ValidationError("Tiêu đề tối thiểu 5 ký tự.")
        return cleaned
