"""GFORS admin for Django 5.2. Uses Django's built-in staff permissions and theme."""

import json

from django import forms
from django.contrib import admin
from django.contrib.admin.widgets import AdminFileWidget
from django.db import models
from django.db.models import Count, Min, OuterRef, Subquery, Sum
from django.db.models.functions import Now
from django.forms.models import BaseInlineFormSet
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html
from django.utils.text import Truncator

from . import models as m


def thumbnail(file, size=52):
    if not file:
        return "—"
    return format_html(
        '<a href="{}" target="_blank" rel="noopener noreferrer" aria-label="Open full image">'
        '<img src="{}" alt="" loading="lazy" width="{}" height="{}" '
        'style="object-fit:contain;border-radius:8px;background:var(--darkened-bg);vertical-align:middle"></a>',
        file.url,
        file.url,
        size,
        size,
    )


class ImageInput(AdminFileWidget):
    def render(self, name, value, attrs=None, renderer=None):
        control = super().render(name, value, attrs, renderer)
        if not getattr(value, "name", None) or not hasattr(value, "url"):
            return control
        return format_html(
            '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">{}{}</div>',
            thumbnail(value, 84),
            control,
        )


class LinesField(forms.CharField):
    """Edit a JSON list of short strings as ordinary lines."""

    def __init__(self, limit=None, **kwargs):
        self.limit = limit
        super().__init__(
            widget=forms.Textarea(attrs={"rows": 4, "class": "vLargeTextField"}),
            help_text="Enter one item per line. Blank lines are ignored.",
            **kwargs,
        )

    def prepare_value(self, value):
        return "\n".join(map(str, value)) if isinstance(value, list) else value

    def clean(self, value):
        text = super().clean(value)
        lines = [item.strip() for item in text.splitlines() if item.strip()]
        if self.limit and any(len(item) > self.limit for item in lines):
            raise forms.ValidationError(f"Keep each item within {self.limit} characters.")
        return lines


class StructuredList(forms.JSONField):
    """Give examples and row-specific feedback for nested API content."""

    def __init__(self, example, limits, **kwargs):
        self.limits = limits
        self.is_timeline = "points" in example
        super().__init__(
            widget=forms.Textarea(
                attrs={
                    "class": "vLargeTextField",
                    "rows": 9,
                    "spellcheck": "false",
                    "style": "font-family:var(--font-family-monospace);line-height:1.5",
                }
            ),
            help_text="Example JSON: " + json.dumps([example]),
            **kwargs,
        )

    def prepare_value(self, value):
        if isinstance(value, list):
            return json.dumps(value, indent=2, ensure_ascii=False)
        return super().prepare_value(value)

    def clean(self, value):
        rows = super().clean(value)
        if not isinstance(rows, list) or not rows:
            raise forms.ValidationError("Enter a non-empty JSON array.")
        days = set()
        for index, row in enumerate(rows, 1):
            if not isinstance(row, dict):
                raise forms.ValidationError(f"Item {index} must be an object.")
            for key, limit in self.limits.items():
                if key == "icon_name" and key not in row:
                    continue
                text = row.get(key)
                if not isinstance(text, str) or not text.strip() or len(text) > limit:
                    raise forms.ValidationError(
                        f"Item {index}: enter text for {key} (up to {limit} characters)."
                    )
            if self.is_timeline:
                day, points = row.get("day"), row.get("points")
                if type(day) is not int or day < 1 or day in days:
                    raise forms.ValidationError(
                        f"Item {index}: use a unique day number starting at 1 or higher."
                    )
                days.add(day)
                if (
                    not isinstance(points, list)
                    or not points
                    or any(not isinstance(p, str) or not p.strip() or len(p) > 500 for p in points)
                ):
                    raise forms.ValidationError(
                        f"Item {index}: add at least one point, up to 500 characters each."
                    )
        return rows


class ProductForm(forms.ModelForm):
    catchphrase = LinesField(255, label="Catchphrases")
    benefits = LinesField()


class BenefitForm(forms.ModelForm):
    benefits_with_days = StructuredList(
        {"day": 1, "title": "First use", "points": ["Describe the first change"]},
        {"title": 255},
        label="Benefit timeline",
    )


class CareForm(forms.ModelForm):
    ingredients_points = LinesField(255, label="Ingredient highlights")
    formulate_items = StructuredList(
        {"name": "Fragrance", "status": "Free from", "icon_name": "leaf"},
        {"name": 255, "status": 100, "icon_name": 100},
        label="Formulation details",
    )


class StoryForm(forms.ModelForm):
    statistics = StructuredList({"value": "10+", "label": "Years"}, {"value": 50, "label": 255})


class PhilosophyForm(forms.ModelForm):
    accordion_items = StructuredList(
        {"title": "Our approach", "description": "Add a short explanation."},
        {"title": 255, "description": 2000},
        label="Expandable sections",
    )


class Editor(admin.ModelAdmin):
    list_per_page = 25
    show_full_result_count = False
    save_on_top = True
    formfield_overrides = {
        models.TextField: {"widget": forms.Textarea(attrs={"rows": 4, "class": "vLargeTextField"})},
        models.ImageField: {"widget": ImageInput},
    }


class SectionAdmin(Editor):
    """Open a single content record directly, respecting the actual primary key."""

    exclude = ("singleton",)
    actions = None

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not self.model._default_manager.exists()

    def changelist_view(self, request, extra_context=None):
        if (
            request.method == "GET"
            and not request.GET
            and self.has_view_or_change_permission(request)
        ):
            ids = list(self.get_queryset(request).values_list("pk", flat=True)[:2])
            route = f"{self.admin_site.name}:{self.opts.app_label}_{self.opts.model_name}"
            if len(ids) == 1:
                return redirect(reverse(route + "_change", args=ids))
            if not ids and self.has_add_permission(request):
                return redirect(reverse(route + "_add"))
        return super().changelist_view(request, extra_context)

    def response_post_save_change(self, request, obj):
        return redirect(
            reverse(f"{self.admin_site.name}:app_list", kwargs={"app_label": self.opts.app_label})
        )

    response_post_save_add = response_post_save_change


class ProductCountAdmin(Editor):
    search_fields = ("name",)
    ordering = ("name",)
    list_display = ("name", "product_count")

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(total_products=Count("products"))

    @admin.display(description="Products", ordering="total_products")
    def product_count(self, obj):
        return obj.total_products


admin.site.register(m.Category, ProductCountAdmin)


@admin.register(m.Store)
class StoreAdmin(ProductCountAdmin):
    list_display = ("name", "brand_mark", "store_type", "product_count")
    list_filter = ("store_type",)

    @admin.display(description="Logo")
    def brand_mark(self, obj):
        return thumbnail(obj.logo)


@admin.register(m.Ingredients)
class IngredientAdmin(ProductCountAdmin):
    list_display = ("name", "icon", "product_count")
    search_fields = ("name", "Skin_Role", "catchphrase")
    fieldsets = (
        ("Ingredient", {"fields": ("name", "catchphrase", "description", "Skin_Role")}),
        ("Artwork", {"fields": ("icon_pic", "display_pic_for_homepage")}),
    )

    @admin.display(description="Icon")
    def icon(self, obj):
        return thumbnail(obj.icon_pic)


@admin.register(m.Certification)
class CertificationAdmin(Editor):
    search_fields = ("certification_name",)
    list_display = ("certification_name", "badge", "created_at")
    ordering = ("certification_name",)

    @admin.display(description="Badge")
    def badge(self, obj):
        return thumbnail(obj.certification_pic)


class KeepOneFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        if any(self.errors):
            return
        if any(form.cleaned_data and not form.cleaned_data.get("DELETE") for form in self.forms):
            return
        if self.initial_form_count() or (
            self.instance._state.adding and self.model is m.ProductPicture
        ):
            raise forms.ValidationError(
                f"Keep at least one {self.model._meta.verbose_name.lower()}."
            )


class Inline(admin.TabularInline):
    extra = 0
    formfield_overrides = Editor.formfield_overrides


class PictureInline(Inline):
    model = m.ProductPicture
    formset = KeepOneFormSet
    fields = ("image",)
    extra = 1
    verbose_name_plural = "Photos · the first image appears on the homepage"


class VariantInline(Inline):
    model = m.ProductVariant
    formset = KeepOneFormSet
    fields = ("size", "size_unit", "price", "stock", "is_active")
    verbose_name_plural = "Sizes, prices and stock"


class FeatureInline(Inline):
    model = m.ProductFeatures
    fields = ("feature_icon", "feature_title", "feature_description")
    classes = ("collapse",)


@admin.register(m.Product)
class ProductAdmin(Editor):
    form = ProductForm
    list_display = (
        "name",
        "cover",
        "category",
        "starting_price",
        "units",
        "is_active",
        "updated_at",
    )
    list_filter = ("is_active", "category")
    list_select_related = ("category",)
    search_fields = ("name", "category__name", "ingredients__name")
    search_help_text = "Search by product, category or ingredient."
    autocomplete_fields = ("category", "ingredients", "shops")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Product", {"fields": ("name", "category", "is_active", "description")}),
        ("Customer information", {"fields": ("catchphrase", "benefits", "how_to_use")}),
        ("Ingredients and availability", {"fields": ("ingredients", "shops")}),
        ("History", {"fields": (("created_at", "updated_at"),), "classes": ("collapse",)}),
    )
    inlines = (PictureInline, VariantInline, FeatureInline)

    def get_queryset(self, request):
        pictures = m.ProductPicture.objects.filter(product_id=OuterRef("pk")).order_by("pk")
        variants = (
            m.ProductVariant.objects.filter(product_id=OuterRef("pk"))
            .order_by()
            .values("product_id")
        )
        return (
            super()
            .get_queryset(request)
            .annotate(
                photo=Subquery(pictures.values("image")[:1]),
                lowest=Subquery(variants.annotate(v=Min("price")).values("v")),
                inventory=Subquery(variants.annotate(v=Sum("stock")).values("v")),
            )
        )

    @admin.display(description="Photo")
    def cover(self, obj):
        return thumbnail(m.ProductPicture(image=obj.photo).image)

    @admin.display(description="From", ordering="lowest")
    def starting_price(self, obj):
        return f"{obj.lowest:,.2f}" if obj.lowest is not None else "No variants"

    @admin.display(description="Total stock", ordering="inventory")
    def units(self, obj):
        if obj.inventory is None:
            return "—"
        if obj.inventory == 0:
            return format_html('<strong style="color:var(--error-fg)">{}</strong>', "Out of stock")
        return obj.inventory


@admin.register(m.ProductVariant)
class StockAdmin(Editor):
    list_display = ("product", "size", "size_unit", "price", "stock", "is_active")
    list_editable = ("price", "stock", "is_active")
    list_select_related = ("product",)
    list_filter = ("is_active", "size_unit")
    search_fields = ("product__name", "size")
    autocomplete_fields = ("product",)
    ordering = ("product__name", "price", "pk")
    search_help_text = "Edit prices and quantities here. Remove sizes on the product page."

    def get_readonly_fields(self, request, obj=None):
        return ("product",) if obj else ()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(m.ProductDetailedBenefits)
class BenefitAdmin(Editor):
    form = BenefitForm
    list_display = ("product", "benefit_title", "feature_title")
    list_select_related = ("product",)
    search_fields = ("product__name", "benefit_title")
    autocomplete_fields = ("product", "certifications")
    fieldsets = (
        (
            "Product and benefits",
            {"fields": ("product", "benefit_title", "benefit_description", "benefits_with_days")},
        ),
        (
            "Benefit artwork",
            {"fields": ("benefit_alpha_pic", "benefit_round_pic", "benefit_small_pic")},
        ),
        ("Ingredients", {"fields": ("ingredient_title", "ingredient_description")}),
        ("Features", {"fields": ("feature_title", "feature_background_pic")}),
        (
            "Certifications",
            {"fields": ("certification_title", "certification_description", "certifications")},
        ),
    )

    def get_readonly_fields(self, request, obj=None):
        return ("product",) if obj else ()


@admin.register(m.ContactSubmissionForm)
class InboxAdmin(Editor):

    list_display = (
        "subject_line",
        "full_name",
        "email",
        "is_read",
        "notes",
        "created_at",
    )

    list_editable = ("is_read", "notes")

    list_filter = ("is_read", "created_at")

    search_fields = (
        "full_name",
        "email",
        "contact_number",
        "subject",
        "message",
        "notes",
    )

    ordering = ("-created_at", "-pk")

    readonly_fields = (
        "full_name",
        "email",
        "contact_number",
        "subject",
        "message",
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Customer message",
            {
                "fields": (
                    "subject",
                    "message",
                    "created_at",
                )
            },
        ),
        (
            "Reply details",
            {
                "fields": (
                    "full_name",
                    "email",
                    "contact_number",
                )
            },
        ),
        (
            "Staff follow-up",
            {
                "fields": (
                    "is_read",
                    "notes",
                    "updated_at",
                )
            },
        ),
    )

    actions = ("mark_read", "mark_unread")

    # Prevent manually creating customer submissions
    def has_add_permission(self, request):
        return False

    # Display unread messages in bold
    @admin.display(description="Subject", ordering="subject")
    def subject_line(self, obj):
        subject = Truncator(obj.subject).chars(64)

        return (
            subject
            if obj.is_read
            else format_html("<strong>{}</strong>", subject)
        )

    # Shared helper for updating message status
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


@admin.register(m.ContactFAQ)
class FAQAdmin(Editor):
    list_display = ("question", "order", "has_video")
    search_fields = ("question", "answer")
    fields = ("question", "answer", "video", "order")

    @admin.display(description="Video", boolean=True)
    def has_video(self, obj):
        return bool(obj.video)


@admin.register(m.RoundTable)
class RoundTableAdmin(Editor):
    search_fields = ("title",)
    list_display = ("title", "artwork")

    @admin.display(description="Image")
    def artwork(self, obj):
        return thumbnail(obj.image)

@admin.register(m.DisplayIngredients)
class DisplayAdmin(SectionAdmin):
    autocomplete_fields = ("ingredients",)


class GalleryInline(Inline):
    model = m.GalleryImage
    fields = ("order", "image")
    extra = 1
    max_num = 15
    verbose_name_plural = "Gallery images · use a different position from 1 to 15 for each image"


@admin.register(m.Gallery)
class GalleryAdmin(SectionAdmin):
    fields = ("label", "heading", "description")
    inlines = (GalleryInline,)


@admin.register(m.Hero)
class HeroAdmin(SectionAdmin):
    fields = ("title", "video", "logo", "sub_logo", "round_tables")
    autocomplete_fields = ("round_tables",)


@admin.register(m.SeeIngrediens)
class SeeIngredientsAdmin(SectionAdmin):
    fields = ("head_title", "cta_title", "ingredients")
    autocomplete_fields = ("ingredients",)


@admin.register(m.OurBestSellers)
class BestSellersAdmin(SectionAdmin):
    fields = ("title", "cta_title", "products")
    autocomplete_fields = ("products",)


@admin.register(m.ProductCollectionPage)
class CollectionAdmin(SectionAdmin):
    fields = ("title", "description", "hero_image", "products")
    autocomplete_fields = ("products",)


@admin.register(m.SkinCareRoutine)
class RoutineAdmin(SectionAdmin):
    fieldsets = tuple(
        (
            f"Step {i}",
            {
                "fields": (
                    f"pic_{i}_title",
                    f"pic_{i}",
                    f"pic_{i}_description",
                    f"pic_{i}_inner_title",
                    f"pic_{i}_inner_description",
                )
            },
        )
        for i in range(1, 4)
    )


@admin.register(m.OurStoryHome)
class HomeStoryAdmin(SectionAdmin):
    fieldsets = (
        ("Overview", {"fields": ("title", "picture", "bottom_description", "cta_title")}),
        (
            "Korean origin",
            {
                "fields": (
                    "Korean_origin_title",
                    "korean_origin_number",
                    "Korean_origin_description",
                )
            },
        ),
        (
            "Global reach",
            {"fields": ("Global_reach_title", "Global_reach_number", "Global_reach_description")},
        ),
        (
            "Next chapter",
            {
                "fields": (
                    "Our_Next_Chapter_title",
                    "Our_Next_Chapter_number",
                    "Our_Next_Chapter_description",
                )
            },
        ),
    )


def contact_sections(prefix):
    return (
        (
            "Company",
            {
                "fields": (
                    "company_name",
                    "business_registration_number",
                    "email",
                    "company_address",
                )
            },
        ),
        (
            "Customer support",
            {
                "fields": (
                    prefix + "_title",
                    prefix + "_description",
                    "phone_number_1",
                    "phone_number_2",
                )
            },
        ),
        ("Opening hours", {"fields": ("working_hours", "lunch_break", "holiday_information")}),
        (
            "Returns and exchanges",
            {
                "fields": (
                    "return_exchange_title",
                    "return_exchange_address",
                    "return_exchange_description",
                )
            },
        ),
    )


@admin.register(m.GFORSFooter)
class FooterAdmin(SectionAdmin):
    fieldsets = (
        ("Brand", {"fields": ("logo", "footer_image", "flag_pic", "copyright_text")}),
        (
            "Social links",
            {
                "fields": (
                    "social_media_1_link",
                    "social_media_1_pic",
                    "social_media_2_link",
                    "social_media_2_pic",
                )
            },
        ),
        *contact_sections("customer_service"),
    )


@admin.register(m.ContactSubmission)
class ContactContentAdmin(SectionAdmin):
    fieldsets = (
        (
            "Contact form content",
            {"fields": ("main_header", "form_title", "form_submission", "pic")},
        ),
        *contact_sections("customer_support"),
    )


admin.site.register([m.ContactPage, m.FAQPicture], SectionAdmin)


def panels(count):
    return tuple(
        (f"Panel {i}", {"fields": (f"title_{i}", f"icon_{i}", f"description_{i}")})
        for i in range(1, count + 1)
    )


@admin.register(m.ShapingTheFuture)
class FutureAdmin(SectionAdmin):
    fieldsets = (("Introduction", {"fields": ("main_title", "background_video")}), *panels(2))


@admin.register(m.Sustainability)
class SustainabilityAdmin(SectionAdmin):
    fieldsets = (("Introduction", {"fields": ("label", "heading")}), *panels(3))


@admin.register(m.SystemOfCare)
class CareAdmin(SectionAdmin):
    form = CareForm
    fieldsets = (
        ("Overview", {"fields": ("heading", "subtitle", "logo", "researcher_image")}),
        (
            "Ingredients",
            {
                "fields": (
                    "ingredients_title",
                    "ingredients_points",
                    "ingredients_icon",
                    "ingredients_image",
                )
            },
        ),
        ("Formulation", {"fields": ("formulate_title", "formulate_items", "formulate_icon")}),
        (
            "Testing and refinement",
            {
                "fields": (
                    "test_refine_title",
                    "test_refine_description",
                    "test_refine_icon",
                    "test_refine_image",
                )
            },
        ),
        (
            "Certifications",
            {
                "fields": (
                    "certification_caption",
                    "certification_logo_1",
                    "certification_logo_2",
                    "certification_logo_3",
                )
            },
        ),
    )


@admin.register(m.BrandStoryHero)
class BrandStoryAdmin(SectionAdmin):
    form = StoryForm
    fieldsets = (
        ("Introduction", {"fields": ("heading", "description", "cta_title", "statistics")}),
        ("Hero image", {"fields": ("image", "image_small_heading", "image_big_heading")}),
        ("Image overlay", {"fields": ("overlay_title", "overlay_description", "overlay_icon")}),
    )


@admin.register(m.BrandPhilosophy)
class PhilosophyAdmin(SectionAdmin):
    form = PhilosophyForm
    fieldsets = (
        ("Overview", {"fields": ("label", "heading", "image_title", "image")}),
        (
            "Expandable content",
            {"fields": ("accordion_title", "accordion_description", "accordion_items")},
        ),
    )


@admin.register(m.BrandTechnology)
class TechnologyAdmin(SectionAdmin):
    fieldsets = (
        ("Overview", {"fields": ("label", "heading", "description", "image")}),
        ("Technology", {"fields": ("technology_title", "technology_description")}),
    )


@admin.register(m.BrandMissionVision)
class MissionAdmin(SectionAdmin):
    fieldsets = tuple(
        (
            key.title(),
            {
                "fields": tuple(
                    f"{key}_{suffix}"
                    for suffix in ("title", "heading", "description", "icon", "image")
                )
            },
        )
        for key in ("mission", "vision")
    )


@admin.register(m.BrandGlobalStandards)
class StandardsAdmin(SectionAdmin):
    autocomplete_fields = ("certifications",)
    fields = ("label", "heading", "description", "certification_caption", "certifications")




