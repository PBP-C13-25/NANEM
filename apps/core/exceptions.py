"""Exception handler global untuk semua endpoint API (DRF).

Dipasang lewat REST_FRAMEWORK["EXCEPTION_HANDLER"] di config/settings.py.
Sengaja terpisah dari apps/core/api.py: modul autentikasi dimuat saat DRF
sendiri sedang dimuat, jadi tidak boleh meng-import rest_framework.views.
"""
import logging

from django.conf import settings
from django.http import Http404
from rest_framework import exceptions, status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler

logger = logging.getLogger(__name__)

NOT_FOUND_MESSAGE = "Data tidak ditemukan."
SERVER_ERROR_MESSAGE = "Terjadi kesalahan pada server. Coba lagi nanti."


def _as_message_list(value):
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value]
    return [str(value)]


def api_exception_handler(exc, context):
    """Satu format error untuk SEMUA endpoint API.

    - Error input (ValidationError) -> {"errors": {"field": ["pesan"]}}
      Error yang tidak menempel ke field ada di "__all__" (bukan
      "non_field_errors"), sama seperti error form Django.
    - Error lain (401, 403, 404, 405, 429, ...) -> {"detail": "pesan"}
      404 selalu "Data tidak ditemukan." (pesan bawaan Django berbahasa
      Inggris dan menyebut nama model).
    - Error tak terduga (bug) -> 500 {"detail": "..."} dalam JSON, bukan
      halaman HTML, supaya aplikasi tetap bisa membacanya. Detailnya dicatat
      di log server. Saat DEBUG, Django tetap menampilkan traceback.

    View yang mengembalikan Response({"errors": ...}) sendiri (misalnya dari
    form Django) sudah memakai format yang sama, jadi tidak perlu diubah.
    """
    if isinstance(exc, Http404):
        exc = exceptions.NotFound(NOT_FOUND_MESSAGE)

    response = drf_exception_handler(exc, context)

    if response is None:
        if settings.DEBUG:
            return None  # biarkan Django menampilkan traceback saat development
        logger.exception("Error tak terduga di API", exc_info=exc)
        return Response(
            {"detail": SERVER_ERROR_MESSAGE},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    if isinstance(exc, exceptions.ValidationError):
        data = response.data
        if isinstance(data, dict):
            errors = {}
            for field, messages in data.items():
                key = "__all__" if field == "non_field_errors" else field
                errors.setdefault(key, []).extend(_as_message_list(messages))
        else:
            errors = {"__all__": _as_message_list(data)}
        response.data = {"errors": errors}
    elif isinstance(response.data, dict) and "detail" in response.data:
        response.data = {"detail": str(response.data["detail"])}

    return response
