from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('' , views.profile, name = 'profile'),
    path('register/' , views.register, name = 'register'),
    path('logout/' , views.set_logout, name = 'logout'),
    path('login/' , views.login, name = 'login'),
]