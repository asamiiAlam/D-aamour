from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Hero
class HeroAdmin(admin.ModelAdmin):
    list_display = ('hero_pic', 'hero_video', 'hero_video_description', 'hero_description', 'logo_pic', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
   
        if Hero.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Hero, HeroAdmin)