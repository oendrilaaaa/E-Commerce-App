from django.apps import AppConfig


class MyshopConfig(AppConfig):
    name = 'shop'
    def ready(self):
        from . import signals
