from channels.generic.websocket import AsyncJsonWebsocketConsumer
from django.core import signing

class OrderConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        token = self.scope['url_route']['kwargs']['token']
        try:
            order_id = signing.loads(token, max_age = 3600)
        except signing.BadSignature:
            await self.close()
            return
        self.room = f"order_{order_id}"      
        await self.channel_layer.group_add(self.room, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.room, self.channel_name)
        
    async def order_update(self, event):
        await self.send_json({"msg":event["text"]})
    