"""Tes landing page (guest) dan beranda user login."""
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from apps.plants.models import Plant
from apps.recommendations.konstan import CLIMATE_CRITERIA  # sesuaikan seperti di views.py

APK = "https://example.com/nanem.apk"


class GuestLandingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Plant.objects.create(
            name="Bayam", category="sayur", space_needed="small",
            image_url="https://example.com/bayam.jpg",
        )
        Plant.objects.create(name="Kemangi", category="herbal", space_needed="small")

    def setUp(self):
        self.url = reverse("core:home")

    def test_guest_sees_landing_with_catalog_data(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "home-landing")
        self.assertEqual(response.context["plant_count"], 2)
        self.assertEqual(response.context["bayam_photo"], "https://example.com/bayam.jpg")
        self.assertContains(response, "CC BY-SA 4.0")

    def test_examples_never_exceed_engine_criteria(self):
        response = self.client.get(self.url)

        total = response.context["criteria_total"]
        self.assertEqual(total, len(CLIMATE_CRITERIA))
        for plant in response.context["plant_examples"]:
            self.assertLessEqual(plant["matches"], total)
        self.assertContains(response, f"/{total} kriteria sesuai")

    def test_examples_are_labelled_as_examples(self):
        self.assertContains(self.client.get(self.url), "Contoh: 3 tanaman paling cocok")

    @override_settings(APK_URL="")
    def test_android_promo_hidden_without_apk(self):
        response = self.client.get(self.url)

        self.assertNotContains(response, "Unduh APK")
        self.assertNotContains(response, "ada di Android")

    @override_settings(APK_URL=APK)
    def test_android_promo_shown_with_apk(self):
        response = self.client.get(self.url)

        self.assertContains(response, f'href="{APK}"', count=2)  # hero + bagian Web & Android
        self.assertContains(response, "ada di Android")

    def test_logged_in_user_gets_dashboard_not_landing(self):
        user = get_user_model().objects.create_user(username="jihan", password="x")
        self.client.force_login(user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "home-landing")
        self.assertNotIn("plant_examples", response.context)
        self.assertContains(response, "Koleksi Tanaman")