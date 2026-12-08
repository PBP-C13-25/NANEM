from django.conf import settings
from django.views.generic import TemplateView

from apps.plants.models import Plant
from apps.recommendations.konstan import CLIMATE_CRITERIA  


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            return context

        images = dict(
            Plant.objects.filter(name__in=("Kemangi", "Bayam")).values_list(
                "name", "image_url"
            )
        )
        context.update(
            apk_url=settings.APK_URL,
            bayam_photo=images.get("Bayam"),
            plant_count=Plant.objects.count(),
            criteria_total=len(CLIMATE_CRITERIA),
            plant_examples=[
                {"name": "Tomat", "category": "Sayur", "score": 92, "matches": 3},
                {
                    "name": "Kemangi",
                    "category": "Herbal",
                    "score": 88,
                    "matches": 3,
                    "image_url": images.get("Kemangi"),
                },
                {
                    "name": "Bayam",
                    "category": "Sayur",
                    "score": 81,
                    "matches": 2,
                    "image_url": images.get("Bayam"),
                },
            ],
        )
        return context