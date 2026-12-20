from django.urls import path
from . import views

app_name = 'clusters'

urlpatterns = [
    # Clusters
    path('', views.cluster_list, name='list'),
    path('add/', views.cluster_add, name='add'),
    path('bootstrap/', views.cluster_bootstrap, name='bootstrap'),
    path('<uuid:uuid>/', views.cluster_detail, name='detail'),
    path('<uuid:uuid>/edit/', views.cluster_edit, name='edit'),
    path('<uuid:uuid>/delete/', views.cluster_delete, name='delete'),
    path('<uuid:uuid>/refresh/', views.cluster_refresh, name='refresh'),
    path('<uuid:uuid>/test/', views.cluster_test_connection, name='test'),
    path('<uuid:uuid>/bootstrap-etcd/', views.cluster_bootstrap_etcd, name='bootstrap_etcd'),
    path('<uuid:uuid>/download/talosconfig/', views.download_talosconfig, name='download_talosconfig'),
    path('<uuid:uuid>/download/kubeconfig/', views.download_kubeconfig, name='download_kubeconfig'),
    # Nodes
    path('<uuid:cluster_uuid>/nodes/', views.node_list, name='node_list'),
    path('<uuid:cluster_uuid>/nodes/add/', views.node_add, name='node_add'),
    path('<uuid:cluster_uuid>/node-config/', views.cluster_node_config, name='node_config'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/', views.node_detail, name='node_detail'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/dashboard/', views.node_dashboard, name='node_dashboard'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/dashboard/data/', views.node_dashboard_data, name='node_dashboard_data'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/reboot/', views.node_reboot, name='node_reboot'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/shutdown/', views.node_shutdown, name='node_shutdown'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/reset/', views.node_reset, name='node_reset'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/restart-service/', views.node_restart_service, name='node_restart_service'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/machineconfig/', views.machineconfig_view, name='machineconfig_edit'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/machineconfig/patch/', views.machineconfig_patch, name='machineconfig_patch'),
    path('<uuid:cluster_uuid>/nodes/<str:node_ip>/apply-config/', views.node_apply_config, name='node_apply_config'),
]
