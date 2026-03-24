from django.contrib import admin
from .models import ResearchTopic

@admin.register(ResearchTopic)
class ResearchTopicAdmin(admin.ModelAdmin):
    list_display  = ('title','lead')
    search_fields = ('title','description')