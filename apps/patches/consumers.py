import json
from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer


@database_sync_to_async
def get_job_pk(job_uuid):
    from .models import PatchJob
    return PatchJob.objects.filter(uuid=job_uuid).values_list('pk', flat=True).first()


class PatchProgressConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = None

        if not self.scope['user'].is_authenticated:
            await self.close()
            return

        job_pk = await get_job_pk(self.scope['url_route']['kwargs']['job_uuid'])
        if job_pk is None:
            await self.close()
            return

        # Internal group name keeps using the DB id; it is never exposed to clients.
        self.group_name = f'patch_{job_pk}'

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        if self.group_name:
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        pass

    async def patch_progress(self, event):
        await self.send(json.dumps({
            'type': 'progress',
            'node': event.get('node', ''),
            'status': event.get('status', ''),
            'message': event.get('message', ''),
            'done': event.get('done', False),
        }))
