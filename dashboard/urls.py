from django.urls import path
from .views import dashboard_kpis

urlpatterns = [
    path('home/', dashboard_kpis),
]
