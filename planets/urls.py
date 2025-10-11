from planets import views
from django.urls import path

app_name = 'planets'

urlpatterns = [
    path('', views.hello, name='hello'),
    path('/list', views.planets_list, name='list'),
]