from .models import (
    
    DisplayIngredients,
    GFORSFooter,
    Hero,
    OurBestSellers,
    ProductVariant,
    RoundTable,
    SingletonModelSerializer, 
    Category,
    Ingredients,
    Store,
    Product,
    ProductPicture,
    ContactSubmission

)

from rest_framework import serializers
from django.db import transaction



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
    round_table = RoundTableSerializer(many=True, read_only=True)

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
        fields = [
            "id",
            "name",
            "description",
            "product_count"
        ]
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

        fields = [
            "id",
            "size",
            "price",
            "stock",
            "is_active",
        ]

        read_only_fields = ["id"]
 
class ProductSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True)
    category = CategorySerializer(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True
    )

    ingredients = IngredientsSerializer(
        many=True,
        read_only=True
    )

    ingredient_ids = serializers.PrimaryKeyRelatedField(
        queryset=Ingredients.objects.all(),
        source="ingredients",
        many=True,
        write_only=True,
        allow_empty=False
    )

    shops = StoreSerializer(
        many=True,
        read_only=True
    )

    shop_ids = serializers.PrimaryKeyRelatedField(
        queryset=Store.objects.all(),
        source="shops",
        many=True,
        write_only=True,
        required=False
    )

    pictures = ProductPictureSerializer(
        many=True,
        read_only=True
    )

    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False,
        allow_empty=False
    )

    catchphrase = serializers.ListField(
        child=serializers.CharField(max_length=255),
        allow_empty=False
    )

    benefits = serializers.ListField(
        child=serializers.CharField(),
        allow_empty=False
    )

    quantity = serializers.ListField(
        child=serializers.CharField(max_length=100),
        allow_empty=False
    )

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
            "price",
            "benefits",
            "how_to_use",
            "quantity",
            "pictures",
            "images",
            "is_active",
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
            raise serializers.ValidationError({
                "images": "At least one product image is required."
            })

        return attrs

    @transaction.atomic
    def create(self, validated_data):

        images = validated_data.pop("images")

        product = super().create(validated_data)

        ProductPicture.objects.bulk_create([
            ProductPicture(
                product=product,
                image=image
            )
            for image in images
        ])

        return product

    @transaction.atomic
    def update(self, instance, validated_data):

        images = validated_data.pop("images", [])

        product = super().update(instance, validated_data)

        if images:
            ProductPicture.objects.bulk_create([
                ProductPicture(
                    product=product,
                    image=image
                )
                for image in images
            ])

        return product


class ContactSubmissionSerializer(serializers.Serializer):

    class Meta:
        model = ContactSubmission

        fields = '__all__'


class DisplayIngredientSerializer(serializers.ModelSerializer):
    ingredient_details= IngredientsSerializer(many=True, read_only=True)

    class Meta:
        model = DisplayIngredients

        fields = '__all__'

class  OurBestSellersSerializer(serializers.ModelSerializer):
    products= ProductSerializer(many=True, read_only=True)

    class Meta:
        model = OurBestSellers

        fields ='__all__'