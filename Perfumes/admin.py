
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Ingredient,
    FragranceFamily,
    Product,
    Product_Pictures,
    ProductFragranceLayer,
    Product_Impression_Section,
    Discover_Layer_pictures,
    Product_Pictures
)


# ========================================
# INGREDIENT ADMIN
# ========================================
@admin.register(Product_Pictures)
class ProductPicturesAdmin(admin.ModelAdmin):
    list_display = ["id", "product", "image_preview"]

    search_fields = ["product__name"]

    list_select_related = ["product"]

    readonly_fields = ["image_preview"]

    @admin.display(description="Picture")
    def image_preview(self, obj):

        if obj.image:
            return format_html(
                '<img src="{}" width="100" '
                'style="border-radius: 5px;" />',
                obj.image.url
            )

        return "No image"
@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):

    list_display = ["id", "name"]

    search_fields = ["name", "description"]

    ordering = ["name"]


# ========================================
# FRAGRANCE FAMILY ADMIN
# ========================================

@admin.register(FragranceFamily)
class FragranceFamilyAdmin(admin.ModelAdmin):

    list_display = ["id", "name",  "image_preview"]

    search_fields = ["name",  "description"]

    ordering = ["name"]

    @admin.display(description="Picture")
    def image_preview(self, obj):

        if obj.picture:
            return format_html(
                '<img src="{}" width="70" '
                'style="border-radius: 5px;" />',
                obj.picture.url
            )

        return "No picture"


# ========================================
# PRODUCT PICTURES INLINE
# ========================================

class ProductPicturesInline(admin.TabularInline):

    model = Product_Pictures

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

        if obj and obj.image:
            return format_html(
                '<img src="{}" width="100" '
                'style="border-radius: 5px;" />',
                obj.image.url
            )

        return "No image"


# ========================================
# FRAGRANCE LAYERS INLINE
# ========================================

class ProductFragranceLayerInline(admin.StackedInline):

    model = ProductFragranceLayer

    fields = [
        "layer_type",
        "title",
        "description",
        "product_ingredients",
        "small_pic",
    ]

    extra = 0

    max_num = 3


# ========================================
# PRODUCT IMPRESSION INLINE
# ========================================

class ProductImpressionInline(admin.StackedInline):

    model = Product_Impression_Section

    extra = 0

    max_num = 1


# ========================================
# DISCOVER LAYER PICTURE INLINE
# ========================================

class DiscoverLayerPicturesInline(admin.TabularInline):

    model = Discover_Layer_pictures

    extra = 0

    max_num = 1


# ========================================
# PRODUCT ADMIN
# ========================================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "name",
        "get_fragrance_families",
        "price",
        "size",
        "gender",
        "best_selling",
        "new_arrival",
    ]

    list_display_links = ["id", "name"]

    list_editable = [
        "price",
        "best_selling",
        "new_arrival",
    ]

    list_filter = [
        "gender",
        "mood",
        "fragrance_families",
        "ingredients",
        "best_selling",
        "new_arrival",
        "created_at",
    ]

    search_fields = [
        "name",
        "slug",
        "description",
        "ingredients__name",
        "fragrance_families__name",
    ]

    readonly_fields = [
        "slug",
        "created_at",
        "updated_at",
    ]

    filter_horizontal = [
        "fragrance_families",
        "ingredients",
    ]

    ordering = ["-created_at", "-id"]

    list_per_page = 20

    inlines = [
        ProductPicturesInline,
        ProductFragranceLayerInline,
        ProductImpressionInline,
        DiscoverLayerPicturesInline,
    ]

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "name",
                "slug",
                "description",
            )
        }),

        ("Pricing and Size", {
            "fields": (
                "price",
                "size",
            )
        }),

        ("Fragrance Classification", {
            "fields": (
                "gender",
                "mood",
                "fragrance_families",
                "ingredients",
                "signature_notes",
            )
        }),

        ("Product Information", {
            "fields": (
                "benefits",
                "how_to_use",
            )
        }),

        ("Product Promotion", {
            "fields": (
                "best_selling",
                "new_arrival",
            )
        }),

        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",),
        }),
    )

    def get_queryset(self, request):

        return super().get_queryset(
            request
        ).prefetch_related("fragrance_families")

    @admin.display(description="Fragrance Families")
    def get_fragrance_families(self, obj):

        return ", ".join(
            family.name
            for family in obj.fragrance_families.all()
        )


# ========================================
# FRAGRANCE LAYER ADMIN
# ========================================

@admin.register(ProductFragranceLayer)
class ProductFragranceLayerAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "product",
        "layer_type",
        "title",
    ]

    list_filter = ["layer_type"]

    search_fields = [
        "product__name",
        "title",
        "keywords",
        "description",
    ]

    list_select_related = ["product"]

    ordering = ["product_id", "layer_type"]


# ========================================
# PRODUCT IMPRESSION ADMIN
# ========================================

@admin.register(Product_Impression_Section)
class ProductImpressionSectionAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "product",
        "impression_title",
        "impression_button_text",
        "image_preview",
    ]

    search_fields = [
        "product__name",
        "impression_title",
        "impression_description",
    ]

    list_select_related = ["product"]

    readonly_fields = ["image_preview"]

    @admin.display(description="Impression picture")
    def image_preview(self, obj):

        if obj.impression_pic:
            return format_html(
                '<img src="{}" width="100" '
                'style="border-radius: 5px;" />',
                obj.impression_pic.url
            )

        return "No image"


# ========================================
# DISCOVER LAYER PICTURE ADMIN
# ========================================

@admin.register(Discover_Layer_pictures)
class DiscoverLayerPicturesAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "product",
        "image_preview",
    ]

    search_fields = ["product__name"]

    list_select_related = ["product"]

    readonly_fields = ["image_preview"]

    @admin.display(description="Picture")
    def image_preview(self, obj):

        if obj.image:
            return format_html(
                '<img src="{}" width="100" '
                'style="border-radius: 5px;" />',
                obj.image.url
            )

        return "No image"
