from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsStaffOrReadOnly(BasePermission):

    def is_staff_user(self, user):
        return bool(
            user
            and user.is_authenticated
            and (user.is_staff or user.is_superuser)
        )

    def has_permission(self, request, view):

        # Anyone can access GET, HEAD and OPTIONS
        if request.method in SAFE_METHODS:
            return True

        # Only staff/admin can perform write operations
        return self.is_staff_user(request.user)

    def has_object_permission(self, request, view, obj):

        # Anyone can view individual objects
        if request.method in SAFE_METHODS:
            return True

        # Only staff/admin can modify individual objects
        return self.is_staff_user(request.user)     