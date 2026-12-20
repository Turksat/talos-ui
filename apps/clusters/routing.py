from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(
        r'ws/clusters/(?P<cluster_uuid>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})/events/$',
        consumers.ClusterEventsConsumer.as_asgi(),
    ),
    re_path(
        r'ws/clusters/(?P<cluster_uuid>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})/nodes/(?P<node_ip>[^/]+)/logs/$',
        consumers.NodeLogsConsumer.as_asgi(),
    ),
    re_path(
        r'ws/clusters/(?P<cluster_uuid>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})/nodes/(?P<node_ip>[^/]+)/logs/(?P<service>[^/]+)/$',
        consumers.NodeLogsConsumer.as_asgi(),
    ),
]
