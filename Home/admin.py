from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Hero,
    Footer,
    Our_Recommendations,
    Discover_More_Section,
    BrandStorySection,
    Our_best_seller,
)


class SingletonAdmin(admin.ModelAdmin):
    """Manage a single page section without allowing accidental deletion."""

    def has_add_permission(self, request):
        return (
            super().has_add_permission(request)
            and not self.model._default_manager.exists()
        )

    def has_delete_permission(self, request, obj=None):
        return False


class TimestampedSingletonAdmin(SingletonAdmin):
    readonly_fields = ("created_at", "updated_at")


def render_image(image):
    if not image:
        return "No image"

    return format_html(
        '<img src="{}" alt="Preview" loading="lazy" '
        'style="max-width:140px;max-height:90px;object-fit:contain;'
        'border-radius:6px;" />',
        image.url,
    )


# Home hero
@admin.register(Hero)
class HeroAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "hero_picture_preview", "video_status", "updated_at")
    readonly_fields = (*TimestampedSingletonAdmin.readonly_fields, "hero_picture_preview")
    search_fields = ("hero_description", "hero_video_description")

    @admin.display(description="Hero picture")
    def hero_picture_preview(self, obj):
        return render_image(obj.hero_pic if obj else None)

    @admin.display(description="Video uploaded", boolean=True)
    def video_status(self, obj):
        return bool(obj.hero_video)


# Footer and social links
@admin.register(Footer)
class FooterAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "logo_preview", "email", "short_address", "updated_at")
    readonly_fields = (*TimestampedSingletonAdmin.readonly_fields, "logo_preview")
    search_fields = ("address", "email")

    @admin.display(description="Footer logo")
    def logo_preview(self, obj):
        return render_image(obj.footer_logo if obj else None)

    @admin.display(description="Address")
    def short_address(self, obj):
        address = obj.address or ""
        return address[:80] + ("…" if len(address) > 80 else "") or "—"


# Recommended products
@admin.register(Our_Recommendations)
class OurRecommendationsAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "created_at", "updated_at")
    # Use a dual-list selector for editable, automatically managed M2M fields.
    filter_horizontal = tuple(
        field.name
        for field in Our_Recommendations._meta.many_to_many
        if field.editable and field.remote_field.through._meta.auto_created
    )


# Brand story
@admin.register(BrandStorySection)
class BrandStorySectionAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "section_title", "updated_at")

    @admin.display(description="Section title")
    def section_title(self, obj):
        return getattr(obj, "title", None) or "Brand story"


# Best seller
@admin.register(Our_best_seller)
class OurBestSellerAdmin(TimestampedSingletonAdmin):
    list_display = ("id", "created_at", "updated_at")


# Discover more (the supplied admin does not declare timestamps)
@admin.register(Discover_More_Section)
class DiscoverMoreSectionAdmin(SingletonAdmin):
    list_display = ("id", "section_title")

    @admin.display(description="Section title")
    def section_title(self, obj):
        return getattr(obj, "title1", None) or "Discover more"
