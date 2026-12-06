from django.db.models.signals import post_save
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.dispatch import receiver
from .models import OrderUpdate


@receiver(post_save, sender=OrderUpdate)
def send_update(sender, instance, created, **kwargs):
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f"order_{instance.order_id}",
        {"type":"order_update", "text":instance.update_desc},
    )
