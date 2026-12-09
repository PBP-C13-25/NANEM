from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.core'

    def ready(self):
        # Mendaftarkan skema auth untuk dokumentasi API (drf-spectacular).
        from . import schema  # noqa: F401
