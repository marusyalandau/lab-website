from django.urls import path
from . import views

app_name = 'lab_publications'
urlpatterns = [
    path('', views.publications_view, name='publications')
]
