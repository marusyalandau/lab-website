
from django.contrib import admin
from .models import TeamDescription, Professor, TeamMember

@admin.register(TeamDescription)
class TeamDescriptionAdmin(admin.ModelAdmin):
    class Media:
        css = {
            'all': ('css/ckeditor5_admin.css',)
        }

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Basic Information', {
            'fields': ('full_name', 'email', 'professor_photo')
        }),
        ('CV', {
            'fields': ('cv_title', 'cv_now', 'cv_text')
        }),
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order')
    list_filter = ('role',)
    search_fields = ('name', 'bio')
    list_editable = ('order',)
    ordering = ('role', 'order', 'name')

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'role', 'order')
        }),
        ('Content', {
            'fields': ('bio', 'email', 'photo')
        }),
    )
