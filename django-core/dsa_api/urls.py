from django.urls import path

from dsa_api import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("edge/health/", views.edge_health, name="edge_health"),
]