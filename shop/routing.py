from django.urls import path
from .consumer import OrderConsumer

websocket_urlpatterns = [
    path("ws/track/<str:token>/", OrderConsumer.as_asgi()),
]