from django.shortcuts import render, get_object_or_404
from .models import ResearchTopic

def research(request):
    research_topics = ResearchTopic.objects.prefetch_related('publications').select_related('lead')
    return render(request, 'research.html', {'research_topics': research_topics})