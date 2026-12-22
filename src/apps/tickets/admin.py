from django.contrib import admin

from .models import Attachment, Category, Comment, Priority, Status, Ticket, TicketHistory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "description"]
    search_fields = ["name"]


@admin.register(Priority)
class PriorityAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "level", "description"]
    ordering = ["level"]


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "description"]


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "status",
        "priority",
        "category",
        "created_by",
        "assignee",
        "created_at",
    ]
    list_filter = ["status", "priority", "category"]
    search_fields = ["title", "description"]
    autocomplete_fields = ["created_by", "assignee"]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["id", "ticket", "user", "created_at"]
    search_fields = ["content"]


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ["id", "ticket", "file_name", "file_type", "file_size", "created_at"]


@admin.register(TicketHistory)
class TicketHistoryAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "ticket",
        "action",
        "field_name",
        "old_value",
        "new_value",
        "changed_by",
        "created_at",
    ]
    list_filter = ["action", "field_name"]
