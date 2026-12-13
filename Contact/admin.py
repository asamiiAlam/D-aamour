from django.contrib import admin

# Register your models here.



from .models import (
    ContactHero,
    ContactMap,
    Links
)


@admin.register(ContactHero)
class ContactHeroAdmin(admin.ModelAdmin):

    list_display = ('title', 'updated_at')


@admin.register(ContactMap)
class ContactMapAdmin(admin.ModelAdmin):

    list_display = ('email', 'updated_at')


@admin.register(Links)
class LinksAdmin(admin.ModelAdmin):

    list_display = ('updated_at',)
