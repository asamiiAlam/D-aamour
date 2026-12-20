from django.contrib import admin
from django.utils.html import format_html

from .models import Notes,First_Impression,Find_The_Character_That_Speaks_For_You,FragrancePageHero,Every_Scent_Begins_With_A_Feeling


class SingletonAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return (
            super().has_add_permission(request)
            and not self.model._default_manager.exists()
        )

    def has_delete_permission(self, request, obj=None):
        return False
@admin.register(Notes)
class NotesAdmin(SingletonAdmin):
    list_display = (
        "id",
        "title",
        "created_at",
        "updated_at",
    )
    list_display_links = ("id", "title")
    search_fields = ("title",)
    readonly_fields = ("created_at", "updated_at")
@admin.register(First_Impression)
class First_ImpressionAdmin(SingletonAdmin):
    list_display = (
        "id",
        "title",
        "created_at",
        "updated_at",
    )
    list_display_links = ("id", "title")
    search_fields = ("title",)
    readonly_fields = ("created_at", "updated_at")
@admin.register(Find_The_Character_That_Speaks_For_You)
class Find_The_Character_That_Speaks_For_YouAdmin(SingletonAdmin):
    list_display = (
        "id",
        "title",
        "created_at",
        "updated_at",
    )
    list_display_links = ("id", "title")
    search_fields = ("title",)
    readonly_fields = ("created_at", "updated_at")
@admin.register(FragrancePageHero)
class FragrancePageHeroAdmin(SingletonAdmin):
    list_display = (
        "id",
        "title",
        "background_preview",
        "created_at",
        "updated_at",
    )
    list_display_links = ("id", "title")
    search_fields = ("title", "description")
    readonly_fields = ("created_at", "updated_at", "background_preview")

    @admin.display(description="Background image")
    def background_preview(self, obj):
        if not obj or not obj.background_image:
            return "No image"

        return format_html(
            '<img src="{}" alt="Background preview" loading="lazy" '
            'style="max-width:160px;max-height:90px;object-fit:contain;'
            'border-radius:6px;" />',
            obj.background_image.url,
        )



@admin.register(Every_Scent_Begins_With_A_Feeling)
class Every_Scent_Begins_With_A_FeelingAdmin(SingletonAdmin):
    list_display = (
        "id",
        "title",
        "created_at",
        "updated_at",
    )
    list_display_links = ("id", "title")
    search_fields = ("title",)
    readonly_fields = ("created_at", "updated_at")