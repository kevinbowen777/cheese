from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "cheese.users"
    verbose_name = _("Users")

    def ready(self):
        try:
            import cheese.users.signals  # ruff: ignore[unused-import] F401
        except ImportError:
            pass
