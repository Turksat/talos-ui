from django.urls import path
from . import views

app_name = 'patches'

urlpatterns = [
    path('', views.patch_list, name='list'),
    path('new/', views.patch_create, name='create'),
    path('<uuid:uuid>/edit/', views.patch_edit, name='edit'),
    path('<uuid:uuid>/delete/', views.patch_delete, name='delete'),
    path('<uuid:uuid>/apply/', views.patch_apply, name='apply'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<uuid:uuid>/', views.job_detail, name='job_detail'),
    path('jobs/<uuid:uuid>/status/', views.job_status_api, name='job_status_api'),
    path('api/clusters/<uuid:cluster_uuid>/nodes/', views.get_cluster_nodes, name='cluster_nodes'),
]
