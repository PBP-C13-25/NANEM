from django.db.models import Q
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.permissions import SAFE_METHODS, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.core.schema import error_responses
from apps.plants.models import Plant

from ..forms import CultivationGuideForm
from ..models import CultivationGuide
from .serializers import (
    GuideDetailResponseSerializer,
    GuideInputSerializer,
    GuideListItemSerializer,
    GuideListResponseSerializer,
    GuideSerializer,
    GuideWrappedSerializer,
)

TAGS = ["Panduan Budidaya"]


def _form_errors(form):
    return {
        field: [error["message"] for error in errors]
        for field, errors in form.errors.get_json_data().items()
    }


def _form_data(request, guide=None):
    allowed = CultivationGuideForm.Meta.fields
    data = {}
    if guide is not None:
        data = {field: getattr(guide, field) for field in allowed}
    for key in request.data:
        if key in allowed:
            data[key] = request.data.get(key)
    steps = data.get("planting_steps")
    if isinstance(steps, (list, tuple)):
        data["planting_steps"] = "\n".join(str(step) for step in steps)
    return data


class GuideDetailAPIView(APIView):
    def get_permissions(self):
        if self.request.method in SAFE_METHODS:
            return [IsAuthenticated()]
        return [IsAdminUser()]

    @extend_schema(
        tags=TAGS,
        summary="Panduan satu tanaman (guide null kalau belum ada)",
        responses={200: GuideDetailResponseSerializer, **error_responses(401, 404)},
    )
    def get(self, request, plant_id):
        plant = get_object_or_404(Plant, pk=plant_id)
        guide = CultivationGuide.objects.filter(plant=plant).first()
        return Response(
            {
                "plant": {"id": plant.pk, "name": plant.name},
                "guide": GuideSerializer(guide).data if guide else None,
            }
        )

    @extend_schema(
        tags=TAGS,
        summary="Buat panduan (admin)",
        request=GuideInputSerializer,
        responses={201: GuideWrappedSerializer, **error_responses(400, 401, 403, 404, 409)},
    )
    def post(self, request, plant_id):
        plant = get_object_or_404(Plant, pk=plant_id)
        if CultivationGuide.objects.filter(plant=plant).exists():
            return Response(
                {"detail": "Panduan untuk tanaman ini sudah ada. Gunakan PATCH untuk mengubahnya."},
                status=status.HTTP_409_CONFLICT,
            )
        form = CultivationGuideForm(data=_form_data(request))
        if not form.is_valid():
            return Response({"errors": _form_errors(form)}, status=status.HTTP_400_BAD_REQUEST)
        form.instance.plant = plant
        guide = form.save()
        return Response({"guide": GuideSerializer(guide).data}, status=status.HTTP_201_CREATED)

    @extend_schema(
        tags=TAGS,
        summary="Ubah panduan, hanya field yang dikirim (admin)",
        request=GuideInputSerializer,
        responses={200: GuideWrappedSerializer, **error_responses(400, 401, 403, 404)},
    )
    def patch(self, request, plant_id):
        guide = get_object_or_404(CultivationGuide, plant_id=plant_id)
        form = CultivationGuideForm(data=_form_data(request, guide), instance=guide)
        if not form.is_valid():
            return Response({"errors": _form_errors(form)}, status=status.HTTP_400_BAD_REQUEST)
        guide = form.save()
        return Response({"guide": GuideSerializer(guide).data})

    @extend_schema(
        tags=TAGS,
        summary="Hapus panduan (admin)",
        responses={204: None, **error_responses(401, 403, 404)},
    )
    def delete(self, request, plant_id):
        guide = get_object_or_404(CultivationGuide, plant_id=plant_id)
        guide.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class GuideListAPIView(APIView):
    permission_classes = [IsAdminUser]

    @extend_schema(
        tags=TAGS,
        summary="Status panduan semua tanaman (admin)",
        parameters=[
            OpenApiParameter("q", str, description="Cari nama atau nama ilmiah."),
            OpenApiParameter("status", str, enum=["ada", "belum"]),
        ],
        responses={200: GuideListResponseSerializer, **error_responses(401, 403)},
    )
    def get(self, request):
        plants = Plant.objects.select_related("cultivation_guide").order_by("name", "pk")

        query = request.query_params.get("q", "").strip()
        if query:
            plants = plants.filter(
                Q(name__icontains=query) | Q(scientific_name__icontains=query)
            )

        status_filter = request.query_params.get("status", "").strip()
        if status_filter == "ada":
            plants = plants.filter(cultivation_guide__isnull=False)
        elif status_filter == "belum":
            plants = plants.filter(cultivation_guide__isnull=True)

        total = Plant.objects.count()
        with_guide = CultivationGuide.objects.count()
        return Response(
            {
                "summary": {
                    "total": total,
                    "with_guide": with_guide,
                    "without_guide": total - with_guide,
                },
                "plants": GuideListItemSerializer(plants, many=True).data,
            }
        )
        