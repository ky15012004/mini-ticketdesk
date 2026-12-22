from django.conf import settings
from django.db import models


class Category(models.Model):
    """Danh mục sự cố theo ERD v1."""

    name = models.CharField("Tên danh mục", max_length=100, unique=True)
    description = models.CharField("Mô tả", max_length=255, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Danh mục"
        verbose_name_plural = "Danh mục"

    def __str__(self) -> str:
        return self.name


class Priority(models.Model):
    """Mức độ ưu tiên của Ticket theo ERD v1."""

    name = models.CharField("Tên mức ưu tiên", max_length=50, unique=True)
    level = models.IntegerField("Cấp độ", unique=True)
    description = models.CharField("Mô tả", max_length=255, blank=True)

    class Meta:
        ordering = ["level"]
        verbose_name = "Mức ưu tiên"
        verbose_name_plural = "Mức ưu tiên"

    def __str__(self) -> str:
        return f"{self.name} (L{self.level})"


class Status(models.Model):
    """Trạng thái vòng đời Ticket theo ERD v1."""

    NEW = "new"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

    name = models.CharField("Tên trạng thái", max_length=50, unique=True)
    description = models.CharField("Mô tả", max_length=255, blank=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "Trạng thái"
        verbose_name_plural = "Trạng thái"

    def __str__(self) -> str:
        return self.name


class Ticket(models.Model):
    """Thực thể trung tâm quản lý yêu cầu hỗ trợ nội bộ."""

    title = models.CharField("Tiêu đề", max_length=200)
    description = models.TextField("Mô tả chi tiết")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_tickets",
        db_column="created_by",
        verbose_name="Người tạo",
    )
    assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tickets",
        db_column="assigned_by",
        verbose_name="Người phụ trách",
    )
    priority = models.ForeignKey(
        Priority,
        on_delete=models.PROTECT,
        related_name="tickets",
        verbose_name="Mức ưu tiên",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="tickets",
        verbose_name="Danh mục",
    )
    status = models.ForeignKey(
        Status,
        on_delete=models.PROTECT,
        related_name="tickets",
        verbose_name="Trạng thái",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Ticket"
        verbose_name_plural = "Danh sách Ticket"
        indexes = [
            models.Index(fields=["status", "-created_at"], name="idx_ticket_status_created"),
            models.Index(fields=["created_by", "-created_at"], name="idx_ticket_creator_created"),
            models.Index(fields=["assignee", "status"], name="idx_ticket_assignee_status"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(title=""),
                name="ticket_title_not_empty",
            ),
        ]

    def __str__(self) -> str:
        return f"#{self.pk} {self.title}"


class Attachment(models.Model):
    """Tệp đính kèm minh họa cho Ticket theo ERD v1."""

    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="attachments",
        verbose_name="Ticket",
    )
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="uploaded_attachments",
        db_column="uploaded_by",
        verbose_name="Người tải lên",
    )
    file_name = models.CharField("Tên tệp", max_length=255)
    file_path = models.FileField("Đường dẫn tệp", upload_to="attachments/%Y/%m/")
    file_type = models.CharField("Loại tệp", max_length=50, blank=True)
    file_size = models.BigIntegerField("Dung lượng (bytes)", default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tệp đính kèm"
        verbose_name_plural = "Tệp đính kèm"

    def __str__(self) -> str:
        return self.file_name


class Comment(models.Model):
    """Bình luận trao đổi trên Ticket theo ERD v1 (bổ sung cột content theo review Tuần 3)."""

    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Ticket",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Người bình luận",
    )
    content = models.TextField("Nội dung bình luận")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]
        verbose_name = "Bình luận"
        verbose_name_plural = "Bình luận"

    def __str__(self) -> str:
        return f"Comment #{self.pk} on Ticket #{self.ticket_id}"


class TicketHistory(models.Model):
    """Nhật ký lịch sử thay đổi trạng thái / người phụ trách theo ERD v1."""

    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="histories",
        verbose_name="Ticket",
    )
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ticket_changes",
        db_column="changed_by",
        verbose_name="Người thay đổi",
    )
    action = models.CharField("Hành động", max_length=50)
    field_name = models.CharField("Trường thay đổi", max_length=50, blank=True)
    old_value = models.CharField("Giá trị cũ", max_length=255, blank=True)
    new_value = models.CharField("Giá trị mới", max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Lịch sử Ticket"
        verbose_name_plural = "Lịch sử Ticket"

    def __str__(self) -> str:
        return f"{self.action} on Ticket #{self.ticket_id}"
