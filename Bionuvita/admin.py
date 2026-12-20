
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    BinouvitaCategory,
    BinouvitaConcern,
    BinouvitaIngredient,
    BinouvitaProduct,
    BinouvitaProductImages,
)


# ==========================
# CATEGORY ADMIN
# ==========================

@admin.register(BinouvitaCategory)
class BinouvitaCategoryAdmin(admin.ModelAdmin):

    list_display = ["id", "name"]

    search_fields = ["name", "description"]

    ordering = ["name"]


# ==========================
# CONCERN ADMIN
# ==========================

@admin.register(BinouvitaConcern)
class BinouvitaConcernAdmin(admin.ModelAdmin):

    list_display = ["id", "name", "image_preview"]

    search_fields = ["name", "description"]

    ordering = ["name"]

    @admin.display(description="Image")
    def image_preview(self, obj):

        if obj.image:
            return format_html(
                '<img src="{}" width="70" '
                'style="border-radius: 5px;" />',
                obj.image.url
            )

        return "No image"


# ==========================
# INGREDIENT ADMIN
# ==========================

@admin.register(BinouvitaIngredient)
class BinouvitaIngredientAdmin(admin.ModelAdmin):

    list_display = ["id", "name"]

    search_fields = ["name", "description"]

    ordering = ["name"]

    def has_delete_permission(self, request, obj=None):

        if obj is not None and obj.products.exists():
            return False

        return super().has_delete_permission(request, obj)

    def get_actions(self, request):

        actions = super().get_actions(request)

        actions.pop("delete_selected", None)

        return actions


# ==========================
# PRODUCT IMAGES INLINE
# ==========================

class BinouvitaProductImagesInline(admin.TabularInline):

    model = BinouvitaProductImages

    fields = ["image", "image_preview"]

    readonly_fields = ["image_preview"]

    extra = 1

    min_num = 1

    ordering = ["id"]

    def get_formset(self, request, obj=None, **kwargs):

        kwargs["validate_min"] = True

        return super().get_formset(
            request, obj, **kwargs
        )

    @admin.display(description="Preview")
    def image_preview(self, obj):

        if obj.image:
            return format_html(
                '<img src="{}" width="100" '
                'style="border-radius: 5px;" />',
                obj.image.url
            )

        return "No image"


# ==========================
# PRODUCT ADMIN
# ==========================

@admin.register(BinouvitaProduct)
class BinouvitaProductAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "name",
        "category",
        "price",
        "is_active",
        "created_at",
    ]

    list_display_links = ["id", "name"]

    list_editable = ["price", "is_active"]

    list_filter = [
        "category",
        "concerns",
        "ingredients",
        "is_active",
        "created_at",
    ]

    search_fields = [
        "name",
        "slug",
        "description",
        "category__name",
        "concerns__name",
        "ingredients__name",
    ]

    readonly_fields = [
        "slug",
        "created_at",
        "updated_at",
    ]

    filter_horizontal = [
        "concerns",
        "ingredients",
    ]

    list_select_related = ["category"]

    list_per_page = 20

    ordering = ["-created_at", "-id"]

    inlines = [BinouvitaProductImagesInline]

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "name",
                "slug",
                "description",
            )
        }),

        ("Product Classification", {
            "fields": (
                "category",
                "concerns",
                "ingredients",
            )
        }),

        ("Pricing and Availability", {
            "fields": (
                "price",
                "is_active",
            )
        }),

        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",)
        }),
    )
