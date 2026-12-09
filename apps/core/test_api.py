"""Tes exception handler global dan halaman dokumentasi API."""
from django.http import Http404
from django.test import override_settings
from django.urls import path, reverse
from rest_framework import exceptions, serializers
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.test import APITestCase
from rest_framework.views import APIView


class _NameSerializer(serializers.Serializer):
    name = serializers.CharField()

    def validate(self, attrs):
        if attrs["name"] == "lintas":
            raise serializers.ValidationError("Error lintas field.")
        return attrs


class _ErrorView(APIView):
    """View kecil khusus tes: tiap ?case= melempar satu jenis error."""

    permission_classes = [AllowAny]

    def get(self, request):
        case = request.query_params.get("case")
        if case == "404":
            raise Http404("No Plant matches the given query.")
        if case == "403":
            raise exceptions.PermissionDenied()
        if case == "list":
            raise exceptions.ValidationError(["Pesan satu.", "Pesan dua."])
        if case == "string":
            raise exceptions.ValidationError("Pesan tunggal.")
        if case == "bug":
            raise ZeroDivisionError("bug di view")
        return Response({"ok": True})

    def post(self, request):
        serializer = _NameSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data)


class _LoginRequiredView(APIView):
    def get(self, request):
        return Response({"ok": True})


urlpatterns = [
    path("api/error/", _ErrorView.as_view()),
    path("api/private/", _LoginRequiredView.as_view()),
]


@override_settings(ROOT_URLCONF=__name__)
class ExceptionHandlerTests(APITestCase):
    url = "/api/error/"

    def test_field_errors_are_wrapped(self):
        response = self.client.post(self.url, {}, format="json")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(list(response.data), ["errors"])
        self.assertIn("name", response.data["errors"])

    def test_non_field_errors_become_all(self):
        response = self.client.post(self.url, {"name": "lintas"}, format="json")

        self.assertEqual(response.data, {"errors": {"__all__": ["Error lintas field."]}})

    def test_list_and_string_validation_errors_go_to_all(self):
        as_list = self.client.get(self.url, {"case": "list"})
        as_string = self.client.get(self.url, {"case": "string"})

        self.assertEqual(as_list.data, {"errors": {"__all__": ["Pesan satu.", "Pesan dua."]}})
        self.assertEqual(as_string.data, {"errors": {"__all__": ["Pesan tunggal."]}})

    def test_404_has_generic_message(self):
        response = self.client.get(self.url, {"case": "404"})

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.data, {"detail": "Data tidak ditemukan."})

    def test_other_errors_use_detail(self):
        forbidden = self.client.get(self.url, {"case": "403"})
        not_allowed = self.client.delete(self.url)
        guest = self.client.get("/api/private/")

        for response, code in ((forbidden, 403), (not_allowed, 405), (guest, 401)):
            with self.subTest(code=code):
                self.assertEqual(response.status_code, code)
                self.assertEqual(list(response.data), ["detail"])
                self.assertIsInstance(response.data["detail"], str)

    def test_unexpected_error_returns_json_500(self):
        self.client.raise_request_exception = False

        with self.assertLogs("apps.core.exceptions", level="ERROR"):
            response = self.client.get(self.url, {"case": "bug"})

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json(), {"detail": "Terjadi kesalahan pada server. Coba lagi nanti."})


class ApiDocsTests(APITestCase):
    def test_schema_and_docs_pages_are_public(self):
        for name in ("api-schema", "api-docs", "api-redoc"):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_schema_lists_token_auth_and_endpoints(self):
        schema = self.client.get(reverse("api-schema"), HTTP_ACCEPT="application/json").json()

        self.assertIn("tokenAuth", schema["components"]["securitySchemes"])
        self.assertIn("/api/auth/login/", schema["paths"])
        self.assertIn("/api/recommendations/", schema["paths"])
