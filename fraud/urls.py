from django.urls import path
from .views import fraud_list

urlpatterns = [
    path('alerts/', fraud_list),
]
