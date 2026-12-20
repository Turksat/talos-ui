from django.urls import path
from . import views

app_name = 'upgrades'

urlpatterns = [
    path('image/', views.image_upgrade, name='image'),
    path('k8s/', views.k8s_upgrade, name='k8s'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<uuid:uuid>/', views.job_detail, name='job_detail'),
    path('jobs/<uuid:uuid>/status/', views.job_status_api, name='job_status_api'),
    path('cluster/<uuid:cluster_uuid>/nodes/', views.get_cluster_nodes, name='cluster_nodes_api'),
]
