from rest_framework import serializers
from .models import Discover_Layer_pictures, Product,Product_Pictures,FragranceFamily,ProductFragranceLayer
from django.db import transaction


class FragranceFamilySerializer(serializers.ModelSerializer):
    class Meta:
        model = FragranceFamily
        fields = ['id', 'name', 'description', 'picture', 'title']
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
            'updated_at',
            'benefits',
            'how_to_use',
            'impression_title',
            'impression_description',
            'impression_keywords',
            'impression_button_text',
            'impression_pic',
            'best_selling',
            'new_arrival'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    def create(self, validated_data):

        images = validated_data.pop('images', [])
        if not images:
                raise serializers.ValidationError("At least one image is required.")
        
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
class FragranceLayerSerializer(serializers.ModelSerializer):
    product=serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = ProductFragranceLayer
        fields = ['id', 'title','keyword','description','product','layer_type','small_pic','notes']

from rest_framework.relations import StringRelatedField
class DiscoverLayer_pic_Serializer(serializers.ModelSerializer):
    product=StringRelatedField( read_only=True)
    class Meta:
        model = Discover_Layer_pictures
        fields = ['id', 'product','image']

    


