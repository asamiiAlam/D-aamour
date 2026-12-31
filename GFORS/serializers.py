from .models import (
    BrandGlobalStandards,
    Certification,
    ContactFAQ,
    ContactPage,
    ContactSubmissionForm,
    ContactSubmission,
    DisplayIngredients,
    GFORSFooter,
    Hero,
    ProductFeatures,
    SkinCareRoutine,
    OurBestSellers,
    OurStoryHome,
    ProductVariant,
    RoundTable,
    Category,
    Ingredients,
    Store,
    Product,
    ProductPicture,
    ContactSubmission,
    ProductCollectionPage,
    FAQPicture,
    SeeIngrediens,
    ShapingTheFuture,
    ProductDetailedBenefits,
    BrandMissionVision,
    Sustainability,
)
from Bionuvita.serializers import SingletonModelSerializer
from rest_framework import serializers
from django.db import __all__, transaction
from .views import StandardPagination
# ============================================================
# GFORS FOOTER SERIALIZER
# ============================================================


class GFORSFooterSerializer(SingletonModelSerializer):

    class Meta:
        model = GFORSFooter

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class RoundTableSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoundTable

        fields = "__all__"

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class HeroSerializer(SingletonModelSerializer):
    round_tables = RoundTableSerializer(many=True, read_only=True)
    round_table_ids = serializers.PrimaryKeyRelatedField(
        queryset=RoundTable.objects.all(),
        source="round_tables",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    class Meta:
        model = Hero

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# CATEGORY SERIALIZER
# ============================================================


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"


class CategoryWithCountSerializer(serializers.ModelSerializer):

    product_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "description", "product_count"]


# ============================================================
# INGREDIENTS SERIALIZER
# ============================================================


class IngredientsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ingredients
        fields = "__all__"


# ============================================================
# STORE SERIALIZER
# ============================================================


class StoreSerializer(serializers.ModelSerializer):

    class Meta:
        model = Store
        fields = "__all__"


# ============================================================
# PRODUCT PICTURE SERIALIZER
# ============================================================


class ProductPictureSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductPicture

        fields = [
            "id",
            "image",
            "product",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]


# ============================================================
# PRODUCT SERIALIZER
# ============================================================
class ProductVariantSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductVariant

        fields = "__all__"


class ProductForHomeSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)

    ingredients = IngredientsSerializer(many=True, read_only=True)

    shops = StoreSerializer(many=True, read_only=True)

    first_picture = ProductPictureSerializer(many=True, read_only=True)

    catchphrase = serializers.ListField(
        child=serializers.CharField(max_length=255), allow_empty=False
    )

    benefits = serializers.ListField(child=serializers.CharField(), allow_empty=False)

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "description",
            "catchphrase",
            "category",
            "ingredients",
            "shops",
            "benefits",
            "how_to_use",
            "first_picture",
            "is_active",
            "variants",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class ProductSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )

    ingredients = IngredientsSerializer(many=True, read_only=True)

    ingredient_ids = serializers.PrimaryKeyRelatedField(
        queryset=Ingredients.objects.all(),
        source="ingredients",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    shops = StoreSerializer(many=True, read_only=True)

    shop_ids = serializers.PrimaryKeyRelatedField(
        queryset=Store.objects.all(),
        source="shops",
        many=True,
        write_only=True,
        required=False,
    )

    pictures = ProductPictureSerializer(many=True, read_only=True)

    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False,
        allow_empty=False,
    )

    catchphrase = serializers.ListField(
        child=serializers.CharField(max_length=255), allow_empty=False
    )

    benefits = serializers.ListField(child=serializers.CharField(), allow_empty=False)

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "description",
            "catchphrase",
            "category",
            "category_id",
            "ingredients",
            "ingredient_ids",
            "shops",
            "shop_ids",
            "benefits",
            "how_to_use",
            "pictures",
            "images",
            "is_active",
            "variants",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):

        attrs = super().validate(attrs)

        if self.instance is None and not attrs.get("images"):
            raise serializers.ValidationError(
                {"images": "At least one product image is required."}
            )

        return attrs

    @transaction.atomic
    def create(self, validated_data):

        images = validated_data.pop("images")

        product = super().create(validated_data)

        ProductPicture.objects.bulk_create(
            [ProductPicture(product=product, image=image) for image in images]
        )

        return product

    @transaction.atomic
    def update(self, instance, validated_data):

        images = validated_data.pop("images", [])

        product = super().update(instance, validated_data)

        if images:
            ProductPicture.objects.bulk_create(
                [ProductPicture(product=product, image=image) for image in images]
            )

        return product


class ContactSubmissionFormSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContactSubmissionForm

        exclude = ["notes","is_read"]


class ContactSubmissionFormEditSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmissionForm

        fields = "__all__"
        read_only_fields = [
            "full_name",
            "subject",
            "email",
            "contact_number",
            "message",
            "created_at",
            "updated_at",
        ]


class ContactSubmissionSerializer(SingletonModelSerializer):

    class Meta:
        model = ContactSubmission

        exclude = ["singleton"]


class SkinCareRoutineSerializer(SingletonModelSerializer):

    class Meta:
        model = SkinCareRoutine

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class DisplayIngredientSerializer(serializers.ModelSerializer):
    ingredients = IngredientsSerializer(many=True, read_only=True)
    ingredient_ids = serializers.PrimaryKeyRelatedField(
        queryset=Ingredients.objects.all(),
        source="ingredients",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    class Meta:
        model = DisplayIngredients

        fields = "__all__"


from django.db.models import Count, F

# ============================================================
# OUR BEST SELLERS SERIALIZER
# ============================================================
class ProductCardSerializer(serializers.ModelSerializer):

    category = CategorySerializer(read_only=True)

    pictures = ProductPictureSerializer(
        many=True,
        read_only=True
    )

    variants = ProductVariantSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "description",
            "category",
            "pictures",
            "variants",
        ]

class OurBestSellersSerializer(SingletonModelSerializer):

    products = ProductCardSerializer(many=True, read_only=True)

    product_ids = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(), source="products", many=True, write_only=True
    )

    categories = serializers.SerializerMethodField()

    def get_categories(self, obj):

        return (
            obj.products.values("category_id", category_name=F("category__name"))
            .annotate(product_count=Count("id"))
            .order_by("category_name")
        )

    class Meta:
        model = OurBestSellers

        fields = [
            "id",
            "title",
            "cta_title",
            "products",
            "product_ids",
            "categories",
        ]

        read_only_fields = ["id"]


# ============================================================
# PRODUCT SERIALIZER
# ============================================================

class ProductCollectionItemSerializer(serializers.ModelSerializer):

    category = CategorySerializer(read_only=True)

    ingredients = IngredientsSerializer(
        many=True,
        read_only=True
    )

    pictures = ProductPictureSerializer(
        many=True,
        read_only=True
    )

    variants = ProductVariantSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "description",
            "catchphrase",
            "category",
            "ingredients",
            "benefits",
            "how_to_use",
            "pictures",
            "is_active",
            "variants",
        ]
class ProductCollectionPageSerializer(SingletonModelSerializer):

    products = serializers.SerializerMethodField()

    product_ids = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source="products",
        many=True,
        write_only=True,
        allow_empty=False
    )

    def get_products(self, obj):

        request = self.context["request"]

        queryset = obj.products.select_related(
            "category"
        ).prefetch_related(
            "ingredients",
            "pictures",
            "variants",
        ).order_by("-id")

        paginator = StandardPagination()

        page = paginator.paginate_queryset(
            queryset,
            request
        )

        serializer = ProductCollectionItemSerializer(
            page,
            many=True,
            context=self.context
        )

        return paginator.get_paginated_response(
            serializer.data
        ).data

    class Meta:
        model = ProductCollectionPage

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]
# ============================================================
# FAQ PICTURE SERIALIZER
# ============================================================


class FAQPictureSerializer(SingletonModelSerializer):

    class Meta:
        model = FAQPicture

        fields = "__all__"

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# OUR STORY HOME SERIALIZER
# ============================================================
class OurStoryHomeSerializer(SingletonModelSerializer):

    class Meta:
        model = OurStoryHome

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# SEE INGREDIENS SERIALIZER
# ============================================================
class SeeIngrediensSerializer(SingletonModelSerializer):
    ingredients = IngredientsSerializer(many=True, read_only=True)
    ingredient_ids = serializers.PrimaryKeyRelatedField(
        queryset=Ingredients.objects.all(),
        source="ingredients",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    class Meta:
        model = SeeIngrediens

        exclude = ["singleton"]


# ============================================================
# Shaping The FUture SERIALIZER
# ============================================================
class ShapingTheFutureSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShapingTheFuture

        exclude = ["singleton"]


from .models import SystemOfCare

# ============================================================
# FORMULATE ITEM SERIALIZER
# ============================================================


class FormulateItemSerializer(serializers.Serializer):

    name = serializers.CharField(max_length=255)

    status = serializers.CharField(max_length=100)

    icon_name = serializers.CharField(max_length=100, required=False)


# ============================================================
# SYSTEM OF CARE SERIALIZER
# ============================================================


class SystemOfCareSerializer(SingletonModelSerializer):

    ingredients_points = serializers.JSONField()

    formulate_items = serializers.JSONField()

    class Meta:
        model = SystemOfCare

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate_ingredients_points(self, value):

        field = serializers.ListField(
            child=serializers.CharField(max_length=255), allow_empty=False
        )

        return field.run_validation(value)

    def validate_formulate_items(self, value):

        serializer = FormulateItemSerializer(data=value, many=True, allow_empty=False)

        serializer.is_valid(raise_exception=True)

        return serializer.validated_data


# ============================================================
# product certifications SERIALIZER
# ============================================================
class CertificationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Certification

        fields = "__all__"

        read_only_fields = ["id"]


# ============================================================
# product Details
# ============================================================
# ============================================================
# PRODUCT BENEFIT TIMELINE ITEM SERIALIZER
# ============================================================


class ProductBenefitTimelineItemSerializer(serializers.Serializer):

    day = serializers.IntegerField(min_value=1)

    title = serializers.CharField(max_length=255)

    points = serializers.ListField(
        child=serializers.CharField(max_length=500), allow_empty=False
    )


class ProductDetailedBenefitsSerializer(serializers.ModelSerializer):
    certifications = CertificationSerializer(many=True, read_only=True)
    benefits_with_days = serializers.JSONField()
    certification_ids = serializers.PrimaryKeyRelatedField(
        queryset=Certification.objects.all(),
        source="certifications",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    def validate_benefits_with_days(self, value):

        serializer = ProductBenefitTimelineItemSerializer(
            data=value, many=True, allow_empty=False
        )

        serializer.is_valid(raise_exception=True)
        validated_data = serializer.validated_data

        days = [item["day"] for item in validated_data]

        if len(days) != len(set(days)):
            raise serializers.ValidationError("Duplicate days are not allowed.")

        return validated_data

    class Meta:
        model = ProductDetailedBenefits

        fields = "__all__"

        read_only_fields = ["id"]


from django.db import transaction
from django.db.models import Max

from rest_framework import serializers

from .models import Gallery, GalleryImage

# ============================================================
# GALLERY IMAGE SERIALIZER
# ============================================================


class GalleryImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = GalleryImage

        fields = "__all__"

        read_only_fields = [
            "id",
            "created_at",
        ]


# ============================================================
# GALLERY IMAGE DISPLAY SERIALIZER
# ============================================================


class GalleryImageDisplaySerializer(serializers.ModelSerializer):

    class Meta:
        model = GalleryImage

        fields = [
            "id",
            "image",
            "order",
        ]


# ============================================================
# GALLERY SERIALIZER
# ============================================================


class GallerySerializer(SingletonModelSerializer):

    images = GalleryImageDisplaySerializer(many=True, read_only=True)

    class Meta:
        model = Gallery

        fields = [
            "id",
            "label",
            "heading",
            "description",
            "images",
        ]

        read_only_fields = ["id"]


from rest_framework import serializers

from .models import (
    BrandStoryHero,
    BrandPhilosophy,
    BrandTechnology,
)

# ============================================================
# 1. BRAND STATISTICS ITEM SERIALIZER
# ============================================================


class BrandStatisticsItemSerializer(serializers.Serializer):

    value = serializers.CharField(max_length=50)

    label = serializers.CharField(max_length=255)


# ============================================================
# 2. BRAND STORY HERO SERIALIZER
# ============================================================


class BrandStoryHeroSerializer(SingletonModelSerializer):

    statistics = serializers.JSONField()

    def validate_statistics(self, value):

        serializer = BrandStatisticsItemSerializer(
            data=value, many=True, allow_empty=False
        )

        serializer.is_valid(raise_exception=True)

        return serializer.validated_data

    class Meta:
        model = BrandStoryHero

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# 3. BRAND PHILOSOPHY ITEM SERIALIZER
# ============================================================


class BrandPhilosophyItemSerializer(serializers.Serializer):

    title = serializers.CharField(max_length=255)

    description = serializers.CharField(max_length=2000)


# ============================================================
# 4. BRAND PHILOSOPHY SERIALIZER
# ============================================================


class BrandPhilosophySerializer(SingletonModelSerializer):

    accordion_items = serializers.JSONField()

    def validate_accordion_items(self, value):

        serializer = BrandPhilosophyItemSerializer(
            data=value, many=True, allow_empty=False
        )

        serializer.is_valid(raise_exception=True)

        return serializer.validated_data

    class Meta:
        model = BrandPhilosophy

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# 5. BRAND TECHNOLOGY SERIALIZER
# ============================================================


class BrandTechnologySerializer(SingletonModelSerializer):

    class Meta:
        model = BrandTechnology

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# Brand Mission Vision SERIALIZER
# ============================================================
class BrandMissionVisionSerializer(SingletonModelSerializer):

    class Meta:
        model = BrandMissionVision

        exclude = ["singleton"]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# SUSTAINABILITY SERIALIZER
# ============================================================


class SustainabilitySerializer(SingletonModelSerializer):

    class Meta:
        model = Sustainability

        exclude = ["singleton"]

        read_only_fields = [
            "id",
        ]


# ============================================================
# BRAND GLOBAL STANDARDS SERIALIZER
# ============================================================


class BrandGlobalStandardsSerializer(SingletonModelSerializer):

    certifications = CertificationSerializer(many=True, read_only=True)

    certification_ids = serializers.PrimaryKeyRelatedField(
        queryset=Certification.objects.all(),
        source="certifications",
        many=True,
        write_only=True,
        allow_empty=False,
    )

    class Meta:
        model = BrandGlobalStandards

        fields = [
            "id",
            "label",
            "heading",
            "description",
            "certifications",
            "certification_ids",
            "certification_caption",
        ]

        read_only_fields = ["id"]


# ============================================================
# PRODUCT FEATURES SERIALIZER
# ============================================================


class ProductFeaturesSerializer(serializers.ModelSerializer):

   

    class Meta:
        model = ProductFeatures

        fields = [
            "id",
            "product",
            "feature_title",
            "feature_description",
            "feature_icon",
        ]

        read_only_fields = ["id"]

# ============================================================
# Contact FAQ SERIALIZER
# ============================================================

class ContactFAQSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContactFAQ

        fields = [
            "id",
            "order",
            "question",
            "answer",
            "video",
        ]

        read_only_fields = ["id"]

class ContactPageSerializer(SingletonModelSerializer):

    class Meta:
        model = ContactPage

        fields = [
            "id",
            "heading",
            "image",
        ]

        read_only_fields = ["id"]