from django.contrib import admin

# Register your models here.
from .models import FragrancePageHero

class FragrancePageHeroAdmin(admin.ModelAdmin):
    list_display = ('id', 'title','description','background_image', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
        if FragrancePageHero.objects.exists():
            return False
        return super().has_add_permission(request)


admin.site.register(FragrancePageHero, FragrancePageHeroAdmin)
