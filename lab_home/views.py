from django.shortcuts import render
from .models import HeroText, News


def home_view(request):
    """Lab title and description"""
    hero = HeroText.objects.first()

    """View for displaying news items."""
    news = News.objects.prefetch_related('pictures')

    news_left = []
    news_right = []

    for i, item in enumerate(news, start=1):
        if i % 2 == 1:
            news_left.append(item)
        else:
            news_right.append(item)

    return render(request, 'home.html', {
        'hero': hero,
        'news_left': news_left,
        'news_right': news_right,
        'news_mobile': news,
    })
