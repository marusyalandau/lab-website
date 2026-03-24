
from django.urls import path
from . import views

app_name = 'lab_team'

urlpatterns = [
    path('', views.team_view, name='team'),
]
