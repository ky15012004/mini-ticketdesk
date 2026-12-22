from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsManager(BasePermission):
    """Chỉ cho phép người dùng có vai trò Quản lý (manager) hoặc superuser."""

    def has_permission(self, request, view) -> bool:
        user = request.user
        return bool(user and user.is_authenticated and (user.is_superuser or user.is_manager))


class IsStaffRole(BasePermission):
    """Cho phép Nhân viên hỗ trợ (agent), Quản lý (manager) hoặc superuser."""

    def has_permission(self, request, view) -> bool:
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and (user.is_superuser or user.is_manager or user.is_agent)
        )


class IsStaffOrOwnerReadOnly(BasePermission):
    """
    - Xóa (DELETE): chỉ Quản lý (manager / superuser).
    - Nhân viên hỗ trợ / Quản lý: được đọc và cập nhật ticket.
    - Khách hàng: chỉ đọc và cập nhật (PATCH/PUT) ticket do chính mình tạo.
    """

    def has_permission(self, request, view) -> bool:
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if request.method == "DELETE":
            return bool(user.is_superuser or user.is_manager)
        return True

    def has_object_permission(self, request, view, obj) -> bool:
        user = request.user
        if request.method == "DELETE":
            return bool(user.is_superuser or user.is_manager)
        if user.is_superuser or user.is_manager or user.is_agent:
            return True
        return obj.created_by_id == user.id and (
            request.method in SAFE_METHODS or request.method in ("POST", "PATCH", "PUT")
        )
