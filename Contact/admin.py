from django.contrib import admin
from django.db import models
from django.utils.html import format_html

from .models import ContactHero, ContactMap, Links,LetsTalk

class LetsTalkAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "subject", "created_at")
    list_display_links = ("id", "full_name")
    search_fields = ("full_name", "email", "subject")
    readonly_fields = ("full_name", "email", "subject", "message", "patch_note", "created_at", "updated_at")

    def has_add_permission(self, request):
        return False  # Disable adding new records

    def has_change_permission(self, request, obj=None):
        return False  # Disable editing existing records

    def has_delete_permission(self, request, obj=None):
        return True  # Allow deleting records
admin.site.register(LetsTalk, LetsTalkAdmin)


class SingletonAdmin(admin.ModelAdmin):
    """Allow one record per contact page section; retain existing content."""

    def has_add_permission(self, request):
        return (
            super().has_add_permission(request)
            and not self.model._default_manager.exists()
        )

    def has_delete_permission(self, request, obj=None):
        return False


class TimestampedSingletonAdmin(SingletonAdmin):
    # Keep the form compatible if a section has only one timestamp field.
    def get_readonly_fields(self, request, obj=None):
        fields = super().get_readonly_fields(request, obj)
        model_fields = {field.name for field in self.model._meta.fields}
        timestamps = tuple(
            name for name in ("created_at", "updated_at") if name in model_fields
        )
        return tuple(dict.fromkeys((*fields, *timestamps)))


# Contact hero
@admin.register(ContactHero)
class ContactHeroAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "title", "banner_preview", "updated_at")
    list_display_links = ("id", "title")
    search_fields = ("title",)
    readonly_fields = ("banner_preview",)

    @admin.display(description="Banner image")
    def banner_preview(self, obj):
        # Discover the image field rather than assuming its name.
        image = next(
            (
                getattr(obj, field.name)
                for field in self.model._meta.fields
                if isinstance(field, models.ImageField)
                and getattr(obj, field.name)
            ),
            None,
        ) if obj else None

        if not image:
            return "No image"

        return format_html(
            '<img src="{}" alt="Banner preview" loading="lazy" '
            'style="max-width:160px;max-height:90px;object-fit:contain;'
            'border-radius:6px;" />',
            image.url,
        )


# Contact information
@admin.register(ContactMap)
class ContactMapAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "email", "updated_at")
    list_display_links = ("id", "email")
    search_fields = ("email",)


# Social media links
@admin.register(Links)
class LinksAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "configured_links", "updated_at")

    @admin.display(description="Configured URL fields")
    def configured_links(self, obj):
        fields = [
            field for field in self.model._meta.fields
            if isinstance(field, models.URLField)
        ]
        count = sum(bool(getattr(obj, field.name)) for field in fields)
        return f"{count} / {len(fields)}"
