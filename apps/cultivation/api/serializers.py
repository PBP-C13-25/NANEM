from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from apps.plants.models import Plant

from ..models import (
    FERTILIZING_FREQUENCY_CHOICES,
    WATERING_FREQUENCY_CHOICES,
    CultivationGuide,
)


class GuideSerializer(serializers.ModelSerializer):
    plant_id = serializers.IntegerField(read_only=True)
    planting_steps = serializers.ListField(
        source="step_list", child=serializers.CharField(), read_only=True
    )
    watering_frequency_label = serializers.CharField(
        source="get_watering_frequency_display", read_only=True
    )
    fertilizing_frequency_label = serializers.CharField(
        source="get_fertilizing_frequency_display", read_only=True
    )
    harvest_label = serializers.CharField(read_only=True)

    class Meta:
        model = CultivationGuide
        fields = (
            "id",
            "plant_id",
            "planting_steps",
            "watering_frequency",
            "watering_frequency_label",
            "watering_note",
            "fertilizing_frequency",
            "fertilizing_frequency_label",
            "fertilizing_note",
            "is_harvestable",
            "harvest_days_min",
            "harvest_days_max",
            "harvest_label",
            "harvest_note",
            "updated_at",
        )


class GuideListItemSerializer(serializers.ModelSerializer):
    category_label = serializers.CharField(source="get_category_display", read_only=True)
    has_guide = serializers.SerializerMethodField()
    guide_updated_at = serializers.SerializerMethodField()

    class Meta:
        model = Plant
        fields = (
            "id",
            "name",
            "scientific_name",
            "category",
            "category_label",
            "has_guide",
            "guide_updated_at",
        )

    def get_has_guide(self, obj) -> bool:
        return hasattr(obj, "cultivation_guide")

    @extend_schema_field(OpenApiTypes.DATETIME)
    def get_guide_updated_at(self, obj):
        guide = getattr(obj, "cultivation_guide", None)
        if guide is None:
            return None
        return serializers.DateTimeField().to_representation(guide.updated_at)
    


# --- Hanya untuk dokumentasi API (Swagger). Validasi tetap lewat CultivationGuideForm. ---


class GuideInputSerializer(serializers.Serializer):
    planting_steps = serializers.ListField(
        child=serializers.CharField(),
        help_text="Langkah tanam berurutan. Boleh juga satu string dipisah baris baru.",
    )
    watering_frequency = serializers.ChoiceField(choices=WATERING_FREQUENCY_CHOICES)
    watering_note = serializers.CharField(required=False, allow_blank=True)
    fertilizing_frequency = serializers.ChoiceField(choices=FERTILIZING_FREQUENCY_CHOICES)
    fertilizing_note = serializers.CharField(required=False, allow_blank=True)
    is_harvestable = serializers.BooleanField()
    harvest_days_min = serializers.IntegerField(required=False, allow_null=True)
    harvest_days_max = serializers.IntegerField(required=False, allow_null=True)
    harvest_note = serializers.CharField(required=False, allow_blank=True)


class GuidePlantSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class GuideDetailResponseSerializer(serializers.Serializer):
    plant = GuidePlantSerializer()
    guide = GuideSerializer(allow_null=True, help_text="null kalau tanaman belum punya panduan.")


class GuideWrappedSerializer(serializers.Serializer):
    guide = GuideSerializer()


class GuideSummarySerializer(serializers.Serializer):
    total = serializers.IntegerField()
    with_guide = serializers.IntegerField()
    without_guide = serializers.IntegerField()


class GuideListResponseSerializer(serializers.Serializer):
    summary = GuideSummarySerializer()
    plants = GuideListItemSerializer(many=True)
