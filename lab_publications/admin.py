from django.contrib import admin
from .models import Publication

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display   = ('title','pub_date','journal_name')
    list_filter    = ('pub_date','journal_name')
    search_fields  = ('title','authors')
    ordering       = ('-pub_date',)
