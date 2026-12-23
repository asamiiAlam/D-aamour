from rest_framework import serializers
from .models import (
    Ingredient,
    Discover_Layer_pictures,
    Product,
    Product_Impression_Section,
    Product_Pictures,
    FragranceFamily,
    ProductFragranceLayer,
)
from django.db import transaction


class FragranceFamilySerializer(serializers.ModelSerializer):
    keywords = serializers.ListField(child=serializers.CharField(), required=False)

    class Meta:
        model = FragranceFamily
        fields = ["id", "name", "description", "picture", "keywords"]


class ProductPictureSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product_Pictures
        fields = ["id", "image"]


class ProductSerializer(serializers.ModelSerializer):

    # Multiple images coming from frontend
    images = serializers.ListField(
        child=serializers.ImageField(), write_only=True, required=False
    )
    # ingredients
    ingredients = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Ingredient.objects.all(),
        required=True,
        allow_empty=False,
    )
    ingredient_names = serializers.StringRelatedField(
        source="ingredients", many=True, read_only=True
    )
    # Display uploaded images in API response
    pictures = ProductPictureSerializer(many=True, read_only=True)
    all_fragrance_families = FragranceFamilySerializer(
        many=True, read_only=True, source="fragrance_families"
    )

    # Accept fragrance family IDs
    fragrance_families = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=FragranceFamily.objects.all(),
        required=True,
        allow_empty=False,
        write_only=True,
    )

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "description",
            "ingredient_names",
            "price",
            "slug",
            "size",
            "gender",
            "fragrance_families",
            "all_fragrance_families",
            "images",
            "pictures",
            "ingredients",
            "signature_notes",
            "mood",
            "created_at",
            "updated_at",
            "benefits",
            "how_to_use",
            "best_selling",
            "mood",
            "new_arrival",
        ]

        read_only_fields = ["id", "created_at", "updated_at", "slug"]

    def create(self, validated_data):

        images = validated_data.pop("images", [])

        if not images:
            raise serializers.ValidationError("At least one image is required.")

        with transaction.atomic():

            product = super().create(validated_data)

            Product_Pictures.objects.bulk_create(
                [Product_Pictures(product=product, image=image) for image in images]
            )

        return product

    def update(self, instance, validated_data):

        images = validated_data.pop("images", [])

        with transaction.atomic():

            product = super().update(instance, validated_data)

            if images:
                Product_Pictures.objects.bulk_create(
                    [Product_Pictures(product=product, image=image) for image in images]
                )

        return product


class FragranceLayerSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = ProductFragranceLayer
        fields = [
            "id",
            "title",
            "description",
            "product",
            "layer_type",
            "small_pic",
            "product_ingredients",
        ]


from rest_framework.relations import StringRelatedField


class DiscoverLayer_pic_Serializer(serializers.ModelSerializer):
    product = StringRelatedField(read_only=True)

    class Meta:
        model = Discover_Layer_pictures
        fields = ["id", "product", "image"]


# fragrance Family serializer 2
class FragranceFamilySerializer_forhome(serializers.ModelSerializer):
    class Meta:
        model = FragranceFamily
        fields = ["id", "name"]


# Product Serializer 2
class FragranceLayerSerializerfor_best_seller(serializers.ModelSerializer):
    class Meta:
        model = ProductFragranceLayer
        fields = ["id", "title", "description", "layer_type", "product_ingredients"]


class ProductSerializer_for_best_seller(serializers.ModelSerializer):
    fragrance_layers = FragranceLayerSerializerfor_best_seller(
        many=True, read_only=True
    )

    pics = serializers.SerializerMethodField()

    def get_pics(self, obj):
        pictures = getattr(obj, "first_pictures", None)

        if pictures is None:
            picture = obj.pictures.order_by("id").first()
        else:
            picture = pictures[0] if pictures else None

        if picture:
            return ProductPictureSerializer(picture, context=self.context).data

        return None

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "size",
            "gender",
            "pics",
            "fragrance_layers",
            "created_at",
            "updated_at",
            "best_selling",
            "new_arrival",
        ]


class ProductSerializer_forhome(serializers.ModelSerializer):
    ingredients = serializers.StringRelatedField(many=True, read_only=True)

    pics = serializers.SerializerMethodField()

    def get_pics(self, obj):

        pictures = getattr(obj, "pics", None)

        if pictures is not None:
            picture = pictures[0] if pictures else None

        else:
            picture = obj.pictures.order_by("id").first()

        if picture:
            return ProductPictureSerializer(picture, context=self.context).data

        return None

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "size",
            "gender",
            "pics",
            "ingredients",
            "created_at",
            "updated_at",
            "best_selling",
            "new_arrival",
        ]


# product impression section serializer
class Product_Impression_Section_Serializer(serializers.ModelSerializer):

    class Meta:
        model = Product_Impression_Section
        fields = [
            "id",
            "product",
            "impression_title",
            "signature_notes_count",
            "fragrance_layers_count",
            "impression_description",
            "impression_keywords",
            "impression_button_text",
            "impression_pic",
        ]


class IngredientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ingredient

        fields = ["id", "name", "description", "created_at", "updated_at"]

        read_only_fields = ["id", "created_at", "updated_at"]
