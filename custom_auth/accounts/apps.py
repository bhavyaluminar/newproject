from django.apps import AppConfig


class AppConfig(AppConfig):
    name = 'accounts'
    def ready(self):
        import accounts.signals
