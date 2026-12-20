from django.db import transaction
from rest_framework import serializers


from .models import (
    BinouvitaCategory,
    BinouvitaConcern,
    BinouvitaIngredient,
    BinouvitaProduct,
    BinouvitaProductImages,
)


class BinouvitaCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaCategory
        fields = "__all__"


class BinouvitaConcernSerializer(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaConcern
        fields = "__all__"


class BinouvitaIngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = BinouvitaIngredient
        fields = "__all__"


class BinouvitaProductImagesSerializer(serializers.ModelSerializer):
    product=serializers.StringRelatedField(read_only=True)
    class Meta:
        model = BinouvitaProductImages
        fields = ["id", "image","product"]

class BinouvitaProductSerializerForHome(serializers.ModelSerializer):
    picture = serializers.SerializerMethodField()
    category=serializers.StringRelatedField(read_only=True)
    concerns=serializers.StringRelatedField(many=True,read_only=True)
    ingredients=serializers.StringRelatedField(many=True,read_only=True)
    def get_picture(self, obj):
        picture = obj.images.first()
        if picture:
            return picture.image.url
        return None
    class Meta:
        model = BinouvitaProduct

        fields = [
            "id",
            "name",
            "slug",
            "price",
            "picture",
            "category",
            "concerns",
            "ingredients",
           
        ]

        read_only_fields = [
            "id",
            "slug",
            
        ]
class BinouvitaProductSerializer(serializers.ModelSerializer):

    # Accept multiple images from frontend
    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    # Return uploaded images to frontend
    pictures = BinouvitaProductImagesSerializer(
        source="images",
        many=True,
        read_only=True
    )

    class Meta:
        model = BinouvitaProduct

        fields = [
            "id",
            "name",
            "slug",
            "description",
            "price",
            "is_active",
            "images",
            "pictures",
            "category",
            "concerns",
            "ingredients",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "slug",
            "created_at",
            "updated_at"
        ]

    def create(self, validated_data):

        images = validated_data.pop("images", [])

        if not images:
            raise serializers.ValidationError({
                "images": "At least one image is required."
            })

        with transaction.atomic():

            product = super().create(validated_data)

            for image in images:
                BinouvitaProductImages.objects.create(
                    product=product,
                    image=image
                )

        return product

    def update(self, instance, validated_data):

        images = validated_data.pop("images", [])

        with transaction.atomic():

            product = super().update(
                instance,
                validated_data
            )

            for image in images:
                BinouvitaProductImages.objects.create(
                    product=product,
                    image=image
                )

        return product
