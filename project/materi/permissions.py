from rest_framework.permissions import BasePermission, SAFE_METHODS


def _get_active_user(request):
    user = getattr(request, "user", None)
    if user is None or not getattr(user, "is_active", False):
        return None
    if getattr(user, "pk", None) is None and getattr(user, "id_user", None) is None:
        return None
    return user


class IsAuthenticatedCustomUser(BasePermission):
    """Memastikan request sudah lolos CustomJWTAuthentication dan user aktif."""

    def has_permission(self, request, view):
        return _get_active_user(request) is not None


class IsAdminRole(BasePermission):
    """Hanya mengizinkan user aktif dengan role admin."""

    def has_permission(self, request, view):
        user = _get_active_user(request)
        return bool(user and getattr(user, "role", None) == "admin")


class IsAdminOrDosenRole(BasePermission):
    """Mengizinkan user aktif dengan role admin atau dosen."""

    def has_permission(self, request, view):
        user = _get_active_user(request)
        return bool(user and getattr(user, "role", None) in ("admin", "dosen"))


class IsAdminOrReadOnlyForAuthenticated(BasePermission):
    """User aktif bisa baca (GET/HEAD/OPTIONS), tapi ubah/hapus/tambah khusus admin."""

    def has_permission(self, request, view):
        user = _get_active_user(request)
        if not user:
            return False
        if request.method in SAFE_METHODS:
            return True
        return getattr(user, "role", None) == "admin"