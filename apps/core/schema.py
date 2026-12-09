"""Bagian bersama untuk dokumentasi API (drf-spectacular / Swagger).

Dipakai semua modul supaya bentuk error di dokumentasi sama dengan
apps.core.exceptions.api_exception_handler:

    from apps.core.schema import error_responses

    @extend_schema(responses={200: MySerializer, **error_responses(400, 401, 404)})

Serializer di file ini HANYA untuk dokumentasi; validasi tetap di form/serializer
masing-masing modul.
"""
from drf_spectacular.extensions import OpenApiAuthenticationExtension
from rest_framework import serializers


class DetailSerializer(serializers.Serializer):
    detail = serializers.CharField(help_text="Pesan untuk ditampilkan ke user.")


class ErrorsSerializer(serializers.Serializer):
    errors = serializers.DictField(
        child=serializers.ListField(child=serializers.CharField()),
        help_text='Pesan per field. Error yang tidak menempel ke field ada di "__all__".',
    )


_ERROR_DESCRIPTIONS = {
    400: "Input tidak valid.",
    401: "Belum login, atau token tidak valid.",
    403: "Sudah login tapi tidak berhak.",
    404: "Data tidak ada, atau milik orang lain.",
    405: "Method tidak didukung.",
    409: "Data sudah ada.",
    429: "Terlalu sering, coba lagi nanti.",
    503: "Layanan pihak ketiga sedang gagal.",
}


def error_responses(*codes):
    """{kode: serializer error} untuk dipakai di extend_schema(responses=...).

    400 memakai bentuk {"errors": {...}}, kode lain {"detail": "..."}.
    """
    from drf_spectacular.utils import OpenApiResponse

    return {
        code: OpenApiResponse(
            response=ErrorsSerializer if code == 400 else DetailSerializer,
            description=_ERROR_DESCRIPTIONS.get(code, ""),
        )
        for code in codes
    }


class MobileSessionScheme(OpenApiAuthenticationExtension):
    """Supaya Swagger mengenali login session (cookie) selain Token."""

    target_class = "apps.core.api.MobileSessionAuthentication"
    name = "sessionAuth"

    def get_security_definition(self, auto_schema):
        return {"type": "apiKey", "in": "cookie", "name": "sessionid"}
