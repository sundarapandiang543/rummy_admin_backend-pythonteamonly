from django.urls import path
from .views import create_user
from .views import create_user, search_user,toggle_user_status


urlpatterns = [
    path('create/', create_user),
    path('search/', search_user),
    path('toggle-status/', toggle_user_status),
]



