from django.urls import path
from .views import transaction_report

urlpatterns = [
    path('transactions/', transaction_report),
]
