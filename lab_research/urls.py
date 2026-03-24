from django.urls import path
from . import views

app_name = 'lab_research'
urlpatterns = [
    path('', views.research, name='research'),
]
