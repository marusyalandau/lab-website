from django.contrib import admin
from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static

# Import distill_path
from django_distill import distill_path

# Import your views or parameter functions
from lab_home.views import home_view
from lab_team.views import team_view
from lab_publications.views import publications_view
from lab_research.views import research
from lab_contact.views import contact_view

# Helper functions for dynamic URLs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('', include('lab_home.urls')),
    path('team/', include('lab_team.urls')),
    path('publications/', include('lab_publications.urls')),
    path('research/', include('lab_research.urls')),
    path('contact/', include('lab_contact.urls')),

    # Home page – static, no params needed
    distill_path(
        '', home_view, name='home',
        distill_func=lambda: None,
        distill_file='home/index.html'
    ),

    # Team page – static, no params
    distill_path(
        'team/', team_view, name='team',
        distill_func=lambda: None,
        distill_file='team/index.html'
    ),

    # Publications list – static
    distill_path(
        'publications/',
        publications_view, name='publications',
        distill_func=lambda: None,
        distill_file='publications/index.html'
    ),


    # Research list – static
    distill_path(
        'research/',
        research, name='research',
        distill_func=lambda: None,
        distill_file='research/index.html'
    ),

    # Contact page – static
    distill_path(
        'contact/',
        contact_view, name='contact',
        distill_func=lambda: None,
        distill_file='contact/index.html'
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += path("__reload__/", include("django_browser_reload.urls")),