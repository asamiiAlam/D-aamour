
from django.contrib import admin
from django.utils.html import format_html
from django.db.models.functions import Now

from django.utils.text import Truncator

from .models import (
    BinouvitaCategory,
    BinouvitaConcern,
    BinouvitaIngredient,
    BinouvitaProductImages,
    BinouvitaCertification,
    BinouvitaProduct,
    ProductHighlight,
    WaysToEnjoy,
    BottleDetails,
    FAQ,
    TrustedBySectionForProduct,
    RepresentativeOfProduct,
    Hero,
    BionuvitaFooter,
    BionuvitaContactInfo,
    BinouvitaContactFormSubmission,
    Shops,
    FindUsOn,
    WellnessNeeds,
    OurProducts,
    OurStory,
    OurProcess,
    QualityPromiseDetails,
    BannersForHome
)


# ============================================================
# REUSABLE ADMIN MIXINS
# ============================================================

class TimestampAdminMixin:

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj))

        model_field_names = {
            field.name for field in self.model._meta.fields
        }

        for field in ("created_at", "updated_at"):
            if field in model_field_names and field not in readonly:
                readonly.append(field)

        return tuple(readonly)


class SingletonAdminMixin(TimestampAdminMixin):

    def has_add_permission(self, request):
        return (
            super().has_add_permission(request)
            and not self.model._default_manager.exists()
        )

    def has_delete_permission(self, request, obj=None):
        return False


class ImagePreviewAdminMixin:

    preview_field = "image"

    @admin.display(description="Image preview")
    def image_preview(self, obj):

        if not obj:
            return "—"

        image = getattr(obj, self.preview_field, None)

        if not image:
            return "No image"

        try:
            url = image.url
        except ValueError:
            return "No image"

        return format_html(
            '<img src="{}" alt="Preview" loading="lazy" '
            'style="max-width:120px;max-height:80px;'
            'object-fit:contain;border-radius:8px;" />',
            url,
        )


# ============================================================
# PRODUCT INLINES
# ============================================================

class BinouvitaProductImagesInline(
    ImagePreviewAdminMixin,
    admin.TabularInline
):
    model = BinouvitaProductImages
    extra = 0

    fields = (
        "image",
        "image_preview",
    )

    readonly_fields = ("image_preview",)


class ProductHighlightInline(
    ImagePreviewAdminMixin,
    admin.TabularInline
):
    model = ProductHighlight
    preview_field = "icon"
    extra = 0

    fields = (
        "title",
        "icon",
        "image_preview",
    )

    readonly_fields = ("image_preview",)


class BottleDetailsInline(admin.TabularInline):

    model = BottleDetails
    extra = 0

    fields = (
        "title",
        "amount",
        "unit",
        "position",
    )

    ordering = ("position", "id")


class FAQInline(admin.StackedInline):

    model = FAQ
    extra = 0

    fields = (
        "order",
        "question",
        "answer",
        "video",
    )

    ordering = ("order", "id")


class TrustedBySectionInline(admin.StackedInline):

    model = TrustedBySectionForProduct
    extra = 0

    fields = (
        "testimony",
        "video",
    )


class WaysToEnjoyInline(admin.StackedInline):

    model = WaysToEnjoy
    extra = 0
    max_num = 1

    fields = (
        ("title_1", "description_1", "pic_1"),
        ("title_2", "description_2", "pic_2"),
        ("title_3", "description_3", "pic_3"),
        ("title_4", "description_4", "pic_4"),
    )


class RepresentativeOfProductInline(admin.StackedInline):

    model = RepresentativeOfProduct
    extra = 0
    max_num = 1

    fields = (
        "title",
        "description",
        "represtative_name",
        "position",
        "image",
    )


# ============================================================
# CATEGORY ADMIN
# ============================================================

@admin.register(BinouvitaCategory)
class BinouvitaCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "product_count",
    )

    list_display_links = (
        "id",
        "name",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = ("name",)

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


# ============================================================
# CONCERN ADMIN
# ============================================================

@admin.register(BinouvitaConcern)
class BinouvitaConcernAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "name",
        "image_preview",
        "product_count",
    )

    list_display_links = (
        "id",
        "name",
    )

    readonly_fields = ("image_preview",)

    search_fields = (
        "name",
        "description",
    )

    ordering = ("name",)

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


# ============================================================
# INGREDIENT ADMIN
# ============================================================

@admin.register(BinouvitaIngredient)
class BinouvitaIngredientAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "product_count",
    )

    list_display_links = (
        "id",
        "name",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = ("name",)

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


# ============================================================
# CERTIFICATION ADMIN
# ============================================================

@admin.register(BinouvitaCertification)
class BinouvitaCertificationAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "name",
        "image_preview",
        "product_count",
    )

    list_display_links = (
        "id",
        "name",
    )

    readonly_fields = ("image_preview",)

    search_fields = (
        "name",
        "description",
    )

    ordering = ("name",)

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


# ============================================================
# MAIN PRODUCT ADMIN
# ============================================================

@admin.register(BinouvitaProduct)
class BinouvitaProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "category",
        "price",
        "is_active",
        "created_at",
    )

    list_display_links = (
        "id",
        "name",
    )

    list_filter = (
        "is_active",
        "category",
        "created_at",
    )

    search_fields = (
        "name",
        "slug",
        "description",
        "category__name",
    )

    autocomplete_fields = (
        "category",
    )

    filter_horizontal = (
        "certificates",
        "concerns",
        "ingredients",
    )

    readonly_fields = (
        "slug",
        "created_at",
        "updated_at",
    )

    ordering = ("-created_at",)

    list_per_page = 25

    save_on_top = True

    fieldsets = (

        ("Product information", {
            "fields": (
                "name",
                "slug",
                "description",
                "category",
                "is_active",
            )
        }),

        ("Pricing", {
            "fields": (
                "price",
            )
        }),

        ("Benefits and usage", {
            "fields": (
                "benefits",
                "how_to_use",
            ),
            "classes": ("collapse",),
        }),

        ("Certifications, concerns and ingredients", {
            "fields": (
                "certificates",
                "concerns",
                "ingredients",
            ),
            "classes": ("collapse",),
        }),

        ("Record timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",),
        }),

    )

    inlines = (
        BinouvitaProductImagesInline,
        ProductHighlightInline,
        BottleDetailsInline,
        FAQInline,
        TrustedBySectionInline,
        WaysToEnjoyInline,
        RepresentativeOfProductInline,
    )


# ============================================================
# PRODUCT IMAGE ADMIN
# ============================================================

@admin.register(BinouvitaProductImages)
class BinouvitaProductImagesAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "product",
        "image_preview",
    )

    list_display_links = (
        "id",
        "product",
    )

    list_select_related = ("product",)

    search_fields = (
        "product__name",
    )

    autocomplete_fields = ("product",)

    readonly_fields = ("image_preview",)


# ============================================================
# PRODUCT HIGHLIGHT ADMIN
# ============================================================

@admin.register(ProductHighlight)
class ProductHighlightAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    preview_field = "icon"

    list_display = (
        "id",
        "title",
        "product",
        "image_preview",
    )

    list_display_links = (
        "id",
        "title",
    )

    list_select_related = ("product",)

    search_fields = (
        "title",
        "product__name",
    )

    autocomplete_fields = ("product",)

    readonly_fields = ("image_preview",)


# ============================================================
# WAYS TO ENJOY ADMIN
# ============================================================

@admin.register(WaysToEnjoy)
class WaysToEnjoyAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "product",
    )

    list_display_links = (
        "id",
        "product",
    )

    search_fields = (
        "product__name",
    )

    autocomplete_fields = ("product",)

    list_select_related = ("product",)


# ============================================================
# BOTTLE DETAILS ADMIN
# ============================================================

@admin.register(BottleDetails)
class BottleDetailsAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "product",
        "title",
        "amount",
        "unit",
        "position",
    )

    list_display_links = (
        "id",
        "title",
    )

    list_filter = ("unit",)

    search_fields = (
        "product__name",
        "title",
    )

    autocomplete_fields = ("product",)

    list_select_related = ("product",)

    ordering = (
        "product__name",
        "position",
        "id",
    )


# ============================================================
# FAQ ADMIN
# ============================================================

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "product",
        "order",
        "question",
        "has_video",
    )

    list_display_links = (
        "id",
        "question",
    )

    list_filter = ("order",)

    search_fields = (
        "product__name",
        "question",
        "answer",
    )

    autocomplete_fields = ("product",)

    list_select_related = ("product",)

    ordering = (
        "product__name",
        "order",
        "id",
    )

    @admin.display(boolean=True, description="Video")
    def has_video(self, obj):
        return bool(obj.video)


# ============================================================
# TRUSTED BY ADMIN
# ============================================================

@admin.register(TrustedBySectionForProduct)
class TrustedBySectionForProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "product",
        "has_video",
    )

    list_display_links = (
        "id",
        "product",
    )

    search_fields = (
        "product__name",
        "testimony",
    )

    autocomplete_fields = ("product",)

    list_select_related = ("product",)

    @admin.display(boolean=True, description="Video")
    def has_video(self, obj):
        return bool(obj.video)


# ============================================================
# REPRESENTATIVE ADMIN
# ============================================================

@admin.register(RepresentativeOfProduct)
class RepresentativeOfProductAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "product",
        "representative_name",
        "position",
        "image_preview",
    )

    list_display_links = (
        "id",
        "product",
    )

    search_fields = (
        "product__name",
        "representative_name",
        "title",
    )

    autocomplete_fields = ("product",)

    list_select_related = ("product",)

    readonly_fields = ("image_preview",)


# ============================================================
# HERO ADMIN
# ============================================================

@admin.register(Hero)
class HeroAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
        "product_1",
        "product_2",
        "product_3",
        "updated_at",
    )

    search_fields = (
        "title",
        "product_1__name",
        "product_2__name",
        "product_3__name",
    )

    autocomplete_fields = (
        "product_1",
        "product_2",
        "product_3",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Hero content", {
            "fields": (
                "title",
                "banner_video",
            )
        }),

        ("Featured products", {
            "fields": (
                "product_1",
                "product_2",
                "product_3",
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


# ============================================================
# FOOTER ADMIN
# ============================================================

@admin.register(BionuvitaFooter)
class BionuvitaFooterAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "email_1",
        "email_2",
        "updated_at",
    )

    search_fields = (
        "email_1",
        "email_2",
        "address",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Contact details", {
            "fields": (
                "email_1",
                "email_2",
                "address",
            )
        }),

        ("Support and legal navigation", {
            "fields": (
                "support_links",
                "legal_links",
            ),
            "description": (
                "Each item should be an object containing title and url."
            ),
        }),

        ("Brand", {
            "fields": (
                "logo",
                "description",
            )
        }),

        ("Social media", {
            "fields": (
                "fb_link",
                "insta_link",
                "tiktok_link",
                "youtube_link",
            )
        }),

        ("Copyright", {
            "fields": (
                "copyright_text",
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


# ============================================================
# CONTACT INFORMATION ADMIN
# ============================================================

@admin.register(BionuvitaContactInfo)
class BionuvitaContactInfoAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
        "email_1",
        "updated_at",
    )

    search_fields = (
        "title",
        "description",
        "address",
        "email_1",
        "email_2",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Contact page content", {
            "fields": (
                "title",
                "description",
            )
        }),

        ("Location and email", {
            "fields": (
                "address",
                "email_1",
                "email_2",
            )
        }),

        ("Social media", {
            "fields": (
                "social_media_title",
                "fb_link",
                "insta_link",
                "tiktok_link",
                "youtube_link",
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


# ============================================================
# FIND US ON ADMIN
# ============================================================

@admin.register(FindUsOn)
class FindUsOnAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
        "updated_at",
    )

    search_fields = (
        "title",
        "description",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Section content", {
            "fields": (
                "title",
                "description",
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


# ============================================================
# WELLNESS NEEDS ADMIN
# ============================================================

@admin.register(WellnessNeeds)
class WellnessNeedsAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
        "updated_at",
    )

    search_fields = (
        "title",
        "description",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Section content", {
            "fields": (
                "title",
                "description",
            )
        }),

        ("Wellness images", {
            "fields": (
                "pic_1",
                "pic_2",
                "pic_3",
                "pic_4",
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


# ============================================================
# OUR PRODUCTS ADMIN
# ============================================================

@admin.register(OurProducts)
class OurProductsAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
        "product_1",
        "product_2",
        "product_3",
    )

    search_fields = (
        "title",
        "subtitle",
    )

    autocomplete_fields = (
        "product_1",
        "product_2",
        "product_3",
    )

    fieldsets = (

        ("Section content", {
            "fields": (
                "title",
                "subtitle",
            )
        }),

        ("Featured products", {
            "fields": (
                "product_1",
                "product_2",
                "product_3",
            )
        }),

    )


# ============================================================
# OUR STORY ADMIN
# ============================================================

@admin.register(OurStory)
class OurStoryAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
    )

    search_fields = (
        "title",
        "description",
    )

    fieldsets = (

        ("Story content", {
            "fields": (
                "title",
                "description",
                "story_pic",
            )
        }),

    )


# ============================================================
# OUR PROCESS ADMIN
# ============================================================

@admin.register(OurProcess)
class OurProcessAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title",
    )

    search_fields = (
        "title",
        "description",
    )

    fieldsets = (

        ("Introduction", {
            "fields": (
                "title",
                "description",
                "background_pic",
            )
        }),

        ("Step 1", {
            "fields": (
                "step_1_title",
                "step_1_description",
                "step_1_pic",
            )
        }),

        ("Step 2", {
            "fields": (
                "step_2_title",
                "step_2_description",
                "step_2_pic",
            )
        }),

        ("Step 3", {
            "fields": (
                "step_3_title",
                "step_3_description",
                "step_3_pic",
            )
        }),

        ("Step 4", {
            "fields": (
                "step_4_title",
                "step_4_description",
                "step_4_pic",
            )
        }),

    )


# ============================================================
# QUALITY PROMISE ADMIN
# ============================================================

@admin.register(QualityPromiseDetails)
class QualityPromiseDetailsAdmin(
    SingletonAdminMixin,
    admin.ModelAdmin
):

    list_display = (
        "id",
        "title_1",
        "title_2",
        "title_3",
    )

    search_fields = (
        "title_1",
        "title_2",
        "title_3",
    )

    fieldsets = (

        ("Background", {
            "fields": (
                "background_image",
            )
        }),

        ("Promise 1", {
            "fields": (
                "title_1",
                "description_1",
                "small_image_1",
            )
        }),

        ("Promise 2", {
            "fields": (
                "title_2",
                "description_2",
                "small_image_2",
            )
        }),

        ("Promise 3", {
            "fields": (
                "title_3",
                "description_3",
                "small_image_3",
            )
        }),

    )


# ============================================================
# CONTACT FORM SUBMISSIONS ADMIN
# ============================================================

@admin.register(BinouvitaContactFormSubmission)
class BinouvitaContactFormSubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "subject_line",
        "first_name",
        "last_name",
        "email",
        "phone",
        "message_preview",
        "is_read",
        "notes",
        "created_at",
    )

    list_display_links = ("id", "subject_line", "email")

    list_editable = ("is_read", "notes")

    list_filter = ("is_read", "created_at")

    search_fields = (
        "first_name",
        "last_name",
        "email",
        "phone",
        "subject",
        "message",
        "notes",
    )

    readonly_fields = (
        "first_name",
        "last_name",
        "email",
        "phone",
        "subject",
        "message",
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Customer Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "phone",
                )
            },
        ),
        (
            "Customer Message",
            {
                "fields": (
                    "subject",
                    "message",
                    "created_at",
                )
            },
        ),
        (
            "Staff Follow-up",
            {
                "fields": (
                    "is_read",
                    "notes",
                    "updated_at",
                )
            },
        ),
    )

    date_hierarchy = "created_at"

    ordering = ("-created_at", "-pk")

    list_per_page = 30

    actions = ("mark_read", "mark_unread")

    # Prevent manually creating customer submissions
    def has_add_permission(self, request):
        return False

    # Display unread subjects in bold
    @admin.display(description="Subject", ordering="subject")
    def subject_line(self, obj):
        subject = Truncator(obj.subject).chars(64)

        return (
            subject
            if obj.is_read
            else format_html("<strong>{}</strong>", subject)
        )

    # Display a short preview of the customer message
    @admin.display(description="Message")
    def message_preview(self, obj):
        return Truncator(obj.message).chars(80)

    # Shared helper for updating read status
    def _mark(self, request, queryset, read):
        changed = queryset.exclude(
            is_read=read
        ).update(
            is_read=read,   


            
            updated_at=Now(),
        )

        self.message_user(request, f"Messages updated: {changed}")

    # Bulk mark as read
    @admin.action(
        description="Mark selected messages as read",
        permissions=["change"],
    )
    def mark_read(self, request, queryset):
        self._mark(request, queryset, True)

    # Bulk mark as unread
    @admin.action(
        description="Mark selected messages as unread",
        permissions=["change"],
    )
    def mark_unread(self, request, queryset):
        self._mark(request, queryset, False)
# ============================================================
# SHOPS ADMIN
# ============================================================

@admin.register(Shops)
class ShopsAdmin(
    ImagePreviewAdminMixin,
    admin.ModelAdmin
):

    preview_field = "pic"

    list_display = (
        "id",
        "name",
        "website",
        "image_preview",
        "updated_at",
    )

    list_display_links = (
        "id",
        "name",
    )

    search_fields = (
        "name",
        "website",
    )

    readonly_fields = (
        "image_preview",
        "created_at",
        "updated_at",
    )

    ordering = ("name",)

    fieldsets = (

        ("Shop details", {
            "fields": (
                "name",
                "website",
                "pic",
                "image_preview",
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




# ============================================================
# BANNERS FOR HOME ADMIN
# ============================================================

@admin.register(BannersForHome)
class BannersForHomeAdmin(SingletonAdminMixin, admin.ModelAdmin):

    list_display = (
        "id",
        "banner_1_title",
        "banner_2_title",
        "banner_3_title",
        "banner_4_title",
    )

    readonly_fields = (
        "banner_1_preview",
        "banner_2_preview",
        "banner_3_preview",
        "banner_4_preview",
    )

    save_on_top = True

    fieldsets = (

        ("Banner 1", {
            "fields": (
                "banner_1_title",
                "banner_1_description",
                "banner_1",
                "banner_1_preview",
            )
        }),

        ("Banner 2", {
            "fields": (
                "banner_2_title",
                "banner_2_description",
                "banner_2",
                "banner_2_preview",
            )
        }),

        ("Banner 3", {
            "fields": (
                "banner_3_title",
                "banner_3_description",
                "banner_3",
                "banner_3_preview",
            )
        }),

        ("Banner 4", {
            "fields": (
                "banner_4_title",
                "banner_4_description",
                "banner_4",
                "banner_4_preview",
            )
        }),

    )

    def get_banner_preview(self, image):

        if image:
            return format_html(
                '<img src="{}" style="width:350px; '
                'max-width:100%; height:auto; '
                'border-radius:10px; object-fit:contain;" />',
                image.url
            )

        return "No image uploaded"

    @admin.display(description="Banner 1 Preview")
    def banner_1_preview(self, obj):
        return self.get_banner_preview(obj.banner_1)

    @admin.display(description="Banner 2 Preview")
    def banner_2_preview(self, obj):
        return self.get_banner_preview(obj.banner_2)

    @admin.display(description="Banner 3 Preview")
    def banner_3_preview(self, obj):
        return self.get_banner_preview(obj.banner_3)

    @admin.display(description="Banner 4 Preview")
    def banner_4_preview(self, obj):
        return self.get_banner_preview(obj.banner_4)