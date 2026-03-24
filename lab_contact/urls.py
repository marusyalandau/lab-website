from django.urls import path
from .views import contact_view

app_name = 'lab_contact'
urlpatterns = [
    path('', contact_view, name='contact'),
]