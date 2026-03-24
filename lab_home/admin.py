from django.contrib import admin
from .models import HeroText, News, Picture

class PictureInline(admin.TabularInline):
    model = Picture
    extra = 1
    fields = ['image']


@admin.register(HeroText)
class HeroTextAdmin(admin.ModelAdmin):
    class Media:
        css = {
            'all': ('css/ckeditor5_admin.css',)
        }


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'last_date', 'has_pictures')
    list_filter = ('date', 'last_date')
    search_fields = ('title', 'description')
    date_hierarchy = 'date'
    inlines = [PictureInline]

    class Media:
        css = {
            'all': ('css/ckeditor5_admin.css',)
        }
    
    def has_pictures(self, obj):
        return bool(obj.pictures.exists())
    has_pictures.boolean = True
    has_pictures.short_description = 'Pictures'
    

@admin.register(Picture)
class PictureAdmin(admin.ModelAdmin):
    list_display = ['news', 'image']
    list_filter = ['news']