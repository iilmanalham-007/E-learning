from rest_framework import exceptions
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import User


class CustomJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user_id = validated_token.get("user_id") or validated_token.get("id_user")
        if not user_id:
            raise exceptions.AuthenticationFailed("Token tidak memuat identitas user.")

        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed("User tidak ditemukan.")

        if not user.is_active:
            raise exceptions.AuthenticationFailed("Akun user tidak aktif.")

        return user