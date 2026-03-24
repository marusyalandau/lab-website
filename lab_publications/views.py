from django.shortcuts import render, get_object_or_404
from .models import Publication

def publications_view(request):
    publications = Publication.objects.filter(is_chapter=False)
    chapters     = Publication.objects.filter(is_chapter=True)
    return render(request, "publications.html", {
        "publications": publications,
        "chapters": chapters,
    })