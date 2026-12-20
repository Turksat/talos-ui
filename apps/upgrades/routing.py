from django.urls import re_path
from .consumers import UpgradeProgressConsumer

websocket_urlpatterns = [
    re_path(
        r'ws/upgrades/jobs/(?P<job_uuid>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})/progress/$',
        UpgradeProgressConsumer.as_asgi(),
    ),
]
