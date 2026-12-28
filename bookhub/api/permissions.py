from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Разрешает менять объект только его автору."""
    def has_object_permission(self, request, view, obj):
        """Проверяет права пользователя на редактирование."""
        return (request.method in permissions.SAFE_METHODS
                or obj.author == request.user)
