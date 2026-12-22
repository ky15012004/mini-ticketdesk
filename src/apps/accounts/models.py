from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.Model):
    """Bảng danh mục vai trò người dùng theo ERD v1."""

    CUSTOMER = "customer"
    AGENT = "agent"
    MANAGER = "manager"

    name = models.CharField("Tên vai trò", max_length=20, unique=True)
    description = models.CharField("Mô tả", max_length=255, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Vai trò"
        verbose_name_plural = "Vai trò"

    def __str__(self) -> str:
        return self.name


class Department(models.Model):
    """Bảng danh mục phòng ban theo ERD v1."""

    name = models.CharField("Tên phòng ban", max_length=50, unique=True)
    description = models.CharField("Mô tả", max_length=255, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Phòng ban"
        verbose_name_plural = "Phòng ban"

    def __str__(self) -> str:
        return self.name


class User(AbstractUser):
    """Custom User model theo ERD v1, hỗ trợ 3 vai trò customer / agent / manager."""

    role = models.ForeignKey(
        Role,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="users",
        verbose_name="Vai trò",
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="users",
        verbose_name="Phòng ban",
    )
    full_name = models.CharField("Họ và tên", max_length=100, blank=True)
    phone = models.CharField(
        "Số điện thoại",
        max_length=15,
        unique=True,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["username"]
        verbose_name = "Người dùng"
        verbose_name_plural = "Người dùng"

    @property
    def role_name(self) -> str:
        return self.role.name if self.role_id else Role.CUSTOMER

    @property
    def is_customer(self) -> bool:
        return self.role_name == Role.CUSTOMER

    @property
    def is_agent(self) -> bool:
        return self.role_name == Role.AGENT

    @property
    def is_manager(self) -> bool:
        return self.role_name == Role.MANAGER

    def __str__(self) -> str:
        return self.full_name or self.username
