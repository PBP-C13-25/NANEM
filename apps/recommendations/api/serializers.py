"""Serializer API riwayat rekomendasi.

Serializer = penerjemah antara objek model dan JSON:
- ke luar (response): objek RecommendationHistory -> dictionary -> JSON;
- ke dalam (request): JSON -> data yang sudah divalidasi.

Input form rekomendasi TIDAK divalidasi di sini, tapi lewat RecommendationForm
yang sama dengan web (lihat api/views.py), supaya aturannya tidak dobel.
"""
from datetime import timedelta

from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from ..konstan import MEDIUM_CHOICES
from ..models import RecommendationHistory

DEFAULT_PERIOD_DAYS = 90


class HistoryListSerializer(serializers.ModelSerializer):
    """Versi ringkas untuk daftar riwayat."""

    planting_medium_label = serializers.CharField(
        source="get_planting_medium_display", read_only=True
    )
    top_plant = serializers.SerializerMethodField()
    plant_count = serializers.SerializerMethodField()

    class Meta:
        model = RecommendationHistory
        fields = (
            "id",
            "land_name",
            "land_area",
            "planting_medium",
            "planting_medium_label",
            "top_plant",
            "plant_count",
            "created_at",
        )

    def get_top_plant(self, obj) -> str | None:
        plants = obj.recommended_plants or []
        if not plants or not isinstance(plants[0], dict):
            return None
        return plants[0].get("plant_name")

    def get_plant_count(self, obj) -> int:
        return len(obj.recommended_plants or [])


class HistoryDetailSerializer(serializers.ModelSerializer):
    """Versi lengkap (snapshot) untuk detail satu riwayat."""

    planting_medium_label = serializers.CharField(
        source="get_planting_medium_display", read_only=True
    )
    environment = serializers.JSONField(source="environment_snapshot", read_only=True)
    plants = serializers.JSONField(source="recommended_plants", read_only=True)
    period_days = serializers.SerializerMethodField()
    period_start = serializers.SerializerMethodField()

    class Meta:
        model = RecommendationHistory
        fields = (
            "id",
            "land_name",
            "latitude",
            "longitude",
            "land_area",
            "planting_medium",
            "planting_medium_label",
            "environment",
            "plants",
            "period_days",
            "period_start",
            "created_at",
        )

    def get_period_days(self, obj) -> int:
        # Sama dengan HistoryDetailView di web: cari di raw, lalu summary, lalu default 90.
        snapshot = obj.environment_snapshot or {}
        raw = snapshot.get("raw", {})
        summary = snapshot.get("summary", {})
        days = raw.get("period_days") or summary.get("period_days") or DEFAULT_PERIOD_DAYS
        return round(days)

    @extend_schema_field(OpenApiTypes.DATETIME)
    def get_period_start(self, obj):
        start = obj.created_at - timedelta(days=self.get_period_days(obj))
        return serializers.DateTimeField().to_representation(start)


class HistoryUpdateSerializer(serializers.ModelSerializer):
    """Ubah riwayat: HANYA nama lahan (hasil rekomendasi tidak boleh diubah).

    Field lain yang ikut dikirim klien diabaikan, karena tidak ada di `fields`.
    """

    class Meta:
        model = RecommendationHistory
        fields = ("id", "land_name")
        read_only_fields = ("id",)


# --- Hanya untuk dokumentasi API (Swagger). Validasi input tetap lewat
# RecommendationForm yang sama dengan web. ---


class RecommendationRequestSerializer(serializers.Serializer):
    land_name = serializers.CharField()
    latitude = serializers.FloatField(min_value=-90, max_value=90)
    longitude = serializers.FloatField(min_value=-180, max_value=180)
    land_area = serializers.FloatField(help_text="Luas lahan dalam m², lebih dari 0.")
    planting_medium = serializers.ChoiceField(choices=MEDIUM_CHOICES)


class PlantReasonSerializer(serializers.Serializer):
    text = serializers.CharField()
    matched = serializers.BooleanField()


class RecommendedPlantSerializer(serializers.Serializer):
    plant_id = serializers.IntegerField()
    plant_name = serializers.CharField()
    match_percentage = serializers.IntegerField()
    criteria_count = serializers.IntegerField(help_text="Jumlah kriteria iklim yang dinilai.")
    matched_count = serializers.IntegerField()
    reasons = PlantReasonSerializer(many=True)


class EnvironmentSerializer(serializers.Serializer):
    raw = serializers.DictField(help_text="Data cuaca Open-Meteo: temperature, humidity, rainfall, period_days, ...")
    summary = serializers.DictField(help_text="Ringkasan & label untuk ditampilkan, misalnya humidity_label.")


class RecommendationResultSerializer(serializers.Serializer):
    land_name = serializers.CharField()
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    land_area = serializers.FloatField()
    planting_medium = serializers.CharField()
    environment = EnvironmentSerializer()
    plants = RecommendedPlantSerializer(many=True)


class RecommendationResponseSerializer(serializers.Serializer):
    result = RecommendationResultSerializer()
    can_save = serializers.BooleanField(help_text="true kalau sudah login.")
    result_token = serializers.CharField(
        help_text="Hasil bertanda tangan, berlaku 1 hari. Kirim ke POST /api/history/ untuk menyimpan."
    )


class SaveHistoryRequestSerializer(serializers.Serializer):
    result_token = serializers.CharField(
        required=False,
        help_text="Dari POST /api/recommendations/. Kosongkan hanya untuk klien session (web).",
    )


class SaveHistoryResponseSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    created = serializers.BooleanField(help_text="false kalau hasil yang sama sudah tersimpan.")


class HistoryListResponseSerializer(serializers.Serializer):
    histories = HistoryListSerializer(many=True)
