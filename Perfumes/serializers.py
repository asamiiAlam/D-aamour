from rest_framework import serializers
from .models import Product,Product_Pictures,FragranceFamily
from django.db import transaction


class FragranceFamilySerializer(serializers.ModelSerializer):
    class Meta:
        model = FragranceFamily
        fields = ['id', 'name', 'description']
class ProductPictureSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product_Pictures
        fields = ['id', 'image']




class ProductSerializer(serializers.ModelSerializer):

    # Multiple images coming from frontend
    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    # Display uploaded images in API response
    pictures = ProductPictureSerializer(
        many=True,
        read_only=True
    )

    # Accept fragrance family IDs
    fragrance_families = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=FragranceFamily.objects.all()
    )

    class Meta:
        model = Product

        fields = [
            'id',
            'name',
            'description',
            'price',
            'size',
            'gender',
            'fragrance_families',
            'images',
            'pictures',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    def create(self, validated_data):

        images = validated_data.pop('images', [])

        with transaction.atomic():

            product = super().create(validated_data)

            for image in images:
                Product_Pictures.objects.create(
                    product=product,
                    image=image
                )

        return product

    def update(self, instance, validated_data):

        images = validated_data.pop('images', [])

        with transaction.atomic():

            product = super().update(instance, validated_data)

            for image in images:
                Product_Pictures .objects.create(
                    product=product,
                    image=image
                )

        return product
