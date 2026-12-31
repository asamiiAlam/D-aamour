from rest_framework import serializers
from django.db import transaction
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
    BannersForHome,
)

# ============================================================
# REUSABLE SINGLETON SERIALIZER
# ============================================================


class SingletonModelSerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        attrs = super().validate(attrs)

        if self.instance is None and self.Meta.model.objects.exists():
            raise serializers.ValidationError(
                "Only one instance is allowed. Update the existing record."
            )

        return attrs


# ============================================================
# BASIC SERIALIZERS
# ============================================================


class BinouvitaCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaCategory
        fields = ["id", "name", "description"]


class BinouvitaConcernSerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaConcern
        fields = ["id", "name", "description", "image"]


class BinouvitaIngredientSerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaIngredient
        fields = ["id", "name", "description"]


class BinouvitaCertificationSerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaCertification
        fields = ["id", "name", "description", "image"]


class BinouvitaProductImagesSerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaProductImages
        fields = ["id", "product", "image"]


class ProductHighlightSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductHighlight
        fields = ["id", "product", "icon", "title"]


class WaysToEnjoySerializer(serializers.ModelSerializer):

    class Meta:
        model = WaysToEnjoy
        fields = [
            "id",
            "product",
            "title_1",
            "description_1",
            "pic_1",
            "title_2",
            "description_2",
            "pic_2",
            "title_3",
            "description_3",
            "pic_3",
            "title_4",
            "description_4",
            "pic_4",
        ]


class BottleDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = BottleDetails
        fields = [
            "id",
            "product",
            "title",
            "amount",
            "unit",
            "position",
        ]


class FAQSerializer(serializers.ModelSerializer):

    class Meta:
        model = FAQ
        fields = [
            "id",
            "product",
            "order",
            "question",
            "answer",
            "video",
        ]


class TrustedBySectionForProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = TrustedBySectionForProduct
        fields = [
            "id",
            "product",
            "testimony",
            "video",
        ]


class RepresentativeOfProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = RepresentativeOfProduct
        fields = [
            "id",
            "product",
            "title",
            "description",
            "representative_name",
            "position",
            "image",
        ]


# ============================================================
# PRODUCT SERIALIZER
# ============================================================
class CategoryForHomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaCategory
        fields = [
            "id",
            "name",
        ]


class ConcernForHomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaConcern
        fields = ["id", "name"]


class BinouvitaProductsForHomeSerializer(serializers.ModelSerializer):
    one_img = serializers.SerializerMethodField()

    def get_one_img(self, obj):

        if not obj.first_images:
            return None

        image_url = obj.first_images[0].image.url

        request = self.context.get("request")

        if request is not None:
            return request.build_absolute_uri(image_url)

        return image_url

    category = CategoryForHomeSerializer(read_only=True)
    concerns = ConcernForHomeSerializer(many=True, read_only=True)

    class Meta:
        model = BinouvitaProduct
        fields = ["id", "name", "price", "category", "concerns", "one_img"]


class BinouvitaProductSerializer(serializers.ModelSerializer):

    category_details = BinouvitaCategorySerializer(source="category", read_only=True)

    certificates_details = BinouvitaCertificationSerializer(
        source="certificates", many=True, read_only=True
    )

    concerns_details = BinouvitaConcernSerializer(
        source="concerns", many=True, read_only=True
    )

    ingredients_details = BinouvitaIngredientSerializer(
        source="ingredients", many=True, read_only=True
    )

    # Upload multiple images
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(allow_empty_file=False),
        write_only=True,
        required=False,
        allow_empty=False,
    )

    # Return all product images
    images = BinouvitaProductImagesSerializer(many=True, read_only=True)

    highlights = ProductHighlightSerializer(many=True, read_only=True)

    ways_to_enjoy = WaysToEnjoySerializer(read_only=True, allow_null=True)

    bottle_details = BottleDetailsSerializer(many=True, read_only=True)

    faqs = FAQSerializer(many=True, read_only=True)

    trusted_by_section = TrustedBySectionForProductSerializer(many=True, read_only=True)

    representative_details = RepresentativeOfProductSerializer(
        source="representatives", read_only=True, allow_null=True
    )

    class Meta:
        model = BinouvitaProduct

        fields = [
            "id",
            "name",
            "slug",
            "description",
            "benefits",
            "how_to_use",
            "category",
            "category_details",
            "certificates",
            "certificates_details",
            "concerns",
            "concerns_details",
            "ingredients",
            "ingredients_details",
            "price",
            "is_active",
            "uploaded_images",
            "images",
            "highlights",
            "ways_to_enjoy",
            "bottle_details",
            "faqs",
            "trusted_by_section",
            "representative_details",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "slug",
            "created_at",
            "updated_at",
        ]

    # Require at least one image during creation
    def validate(self, attrs):

        if self.instance is None and not attrs.get("uploaded_images"):
            raise serializers.ValidationError(
                {"uploaded_images": ["At least one product image is required."]}
            )

        return attrs

    # Create product with multiple images
    @transaction.atomic
    def create(self, validated_data):

        images = validated_data.pop("uploaded_images")

        product = super().create(validated_data)

        BinouvitaProductImages.objects.bulk_create(
            [BinouvitaProductImages(product=product, image=image) for image in images]
        )

        return product

    @transaction.atomic
    def update(self, instance, validated_data):

      images = validated_data.pop("uploaded_images", [])

      instance = super().update(instance, validated_data)

      if images:
        BinouvitaProductImages.objects.bulk_create([
            BinouvitaProductImages(
                product=instance,
                image=image
            )
            for image in images
        ])

      
      
      
      
      return instance


# ============================================================
# HERO SERIALIZER
# ============================================================
class HeroProductSerializer(serializers.ModelSerializer):

    concerns = ConcernForHomeSerializer(many=True, read_only=True)

    category = CategoryForHomeSerializer(read_only=True)
    one_img = serializers.SerializerMethodField()

    def get_one_img(self, obj):
        images = getattr(obj, "first_images", [])

        if not images:
            return None

        image_url = images[0].image.url
        request = self.context.get("request")

        if request:
            return request.build_absolute_uri(image_url)

        return image_url

    class Meta:
        model = BinouvitaProduct
        fields = ["name", "concerns", "category", "one_img", "price"]


class HeroSerializer(SingletonModelSerializer):

    product_1_details = HeroProductSerializer(
        source="product_1",
        read_only=True,
    )

    product_2_details = HeroProductSerializer(
        source="product_2",
        read_only=True,
    )

    product_3_details = HeroProductSerializer(
        source="product_3",
        read_only=True,
    )

    class Meta:
        model = Hero
        exclude = ["singleton"]

        read_only_fields = [
            "created_at",
            "updated_at",
        ]


# ============================================================
# FOOTER SERIALIZER
# ============================================================


class BionuvitaFooterSerializer(SingletonModelSerializer):

    class Meta:
        model = BionuvitaFooter
        exclude = ["singleton"]

        read_only_fields = [
            "created_at",
            "updated_at",
        ]

    def validate_support_links(self, value):
        return self.validate_link_list(value, "support_links")

    def validate_legal_links(self, value):
        return self.validate_link_list(value, "legal_links")

    @staticmethod
    def validate_link_list(value, field_name):

        if not isinstance(value, list):
            raise serializers.ValidationError(
                f"{field_name} must be a list of objects."
            )

        for index, item in enumerate(value):

            if not isinstance(item, dict):
                raise serializers.ValidationError(
                    f"Item {index + 1} must be an object."
                )

            if not isinstance(item.get("title"), str) or not item["title"].strip():
                raise serializers.ValidationError(
                    f"Item {index + 1} must contain a non-empty title."
                )

            if not isinstance(item.get("url"), str) or not item["url"].strip():
                raise serializers.ValidationError(
                    f"Item {index + 1} must contain a non-empty url."
                )

        return value


# ============================================================
# CONTACT INFORMATION SERIALIZER
# ============================================================


class BionuvitaContactInfoSerializer(SingletonModelSerializer):

    class Meta:
        model = BionuvitaContactInfo
        exclude = ["singleton"]

        read_only_fields = [
            "created_at",
            "updated_at",
        ]


# ============================================================
# FIND US ON SERIALIZER
# ============================================================


class FindUsOnSerializer(SingletonModelSerializer):

    class Meta:
        model = FindUsOn
        exclude = ["singleton"]

        read_only_fields = [
            "created_at",
            "updated_at",
        ]


# ============================================================
# WELLNESS NEEDS SERIALIZER
# ============================================================


class WellnessNeedsSerializer(SingletonModelSerializer):

    class Meta:
        model = WellnessNeeds
        exclude = ["singleton"]

        read_only_fields = [
            "created_at",
            "updated_at",
        ]


# ============================================================
# OUR PRODUCTS SERIALIZER
# ============================================================


class OurProductsSerializer(SingletonModelSerializer):

    product_1_details = HeroProductSerializer(
        source="product_1",
        read_only=True,
    )

    product_2_details = HeroProductSerializer(
        source="product_2",
        read_only=True,
    )

    product_3_details = HeroProductSerializer(
        source="product_3",
        read_only=True,
    )

    class Meta:
        model = OurProducts
        exclude = ["singleton"]


# ============================================================
# OUR STORY SERIALIZER
# ============================================================


class OurStorySerializer(SingletonModelSerializer):

    class Meta:
        model = OurStory
        exclude = ["singleton"]


# ============================================================
# OUR PROCESS SERIALIZER
# ============================================================


class OurProcessSerializer(SingletonModelSerializer):

    class Meta:
        model = OurProcess
        exclude = ["singleton"]


# ============================================================
# QUALITY PROMISE SERIALIZER
# ============================================================


class QualityPromiseDetailsSerializer(SingletonModelSerializer):

    class Meta:
        model = QualityPromiseDetails
        exclude = ["singleton"]


# ============================================================
# CONTACT FORM SUBMISSION SERIALIZER
# ============================================================
class BinouvitaContactFormEditSerializer(serializers.ModelSerializer):

    class Meta:
        model = BinouvitaContactFormSubmission

        fields = "__all__"

        read_only_fields = (
            "id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "subject",
            "message",
            "created_at",
            "updated_at",
        )

class BinouvitaContactFormSubmissionSerializer(serializers.ModelSerializer):

    phone = serializers.CharField(max_length=32)

    class Meta:
        model = BinouvitaContactFormSubmission

        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "subject",
            "message",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


# ============================================================
# SHOPS SERIALIZER
# ============================================================


class ShopsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Shops

        fields = [
            "id",
            "name",
            "pic",
            "website",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class BannerForHomeSerializer(serializers.ModelSerializer):

    class Meta:
        model = BannersForHome
        fields = "__all__"
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class ProductSerializerforCategory(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaProduct
        fields = ["id", "name"]


class CategoryWithProductsSerializer(serializers.ModelSerializer):
    active_products = ProductSerializerforCategory(many=True, read_only=True)

    class Meta:
        model = BinouvitaCategory
        fields = ["id", "name", "description", "active_products"]
