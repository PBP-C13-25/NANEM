"""Serializer API akun.

Input register, login, dan ganti password TIDAK divalidasi di sini, tapi lewat
form yang sama dengan web (RegisterForm, AuthenticationForm, PasswordChangeForm),
supaya aturan password, username unik, dan proteksi is_staff tetap identik.
Serializer ini hanya untuk data user yang dikirim KE aplikasi.
"""
from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "first_name", "is_staff")
        read_only_fields = fields


# --- Hanya untuk dokumentasi API (Swagger). Validasi tetap lewat form web. ---


class RegisterRequestSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    username = serializers.CharField()
    password1 = serializers.CharField(style={"input_type": "password"})
    password2 = serializers.CharField(style={"input_type": "password"})


class LoginRequestSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(style={"input_type": "password"})


class ChangePasswordRequestSerializer(serializers.Serializer):
    old_password = serializers.CharField(style={"input_type": "password"})
    new_password1 = serializers.CharField(style={"input_type": "password"})
    new_password2 = serializers.CharField(style={"input_type": "password"})


class AuthResponseSerializer(serializers.Serializer):
    user = UserSerializer()
    token = serializers.CharField(help_text="Kirim sebagai header: Authorization: Token <token>")


class MeResponseSerializer(serializers.Serializer):
    user = UserSerializer()


class ChangePasswordResponseSerializer(serializers.Serializer):
    detail = serializers.CharField()
    token = serializers.CharField(help_text="Token BARU. Token lama tidak berlaku lagi.")
