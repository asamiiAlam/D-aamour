from django.db import IntegrityError, transaction
from rest_framework import serializers

from Perfumes.models import Product
from Perfumes.serializers import FragranceFamilySerializer, FragranceLayerSerializer, ProductPictureSerializer, ProductSerializer_for_best_seller, ProductSerializer_forhome

from .models import Discover_More_Section, Hero, Footer, Our_Recommendations,BrandStorySection,Our_best_seller


# Reusable Singleton Serializer
class SingletonModelSerializer(serializers.ModelSerializer):

    def duplicate_message(self):
        return (
            f"Only one {self.Meta.model.__name__} "
            "instance is allowed. Use PATCH to update it."
        )

    def validate(self, attrs):

        attrs = super().validate(attrs)

        if self.instance is None and self.Meta.model.objects.exists():
            raise serializers.ValidationError(
                self.duplicate_message()
            )

        return attrs

    def create(self, validated_data):

        try:
            with transaction.atomic():
                return super().create(validated_data)

        except IntegrityError:

            if self.Meta.model.objects.exists():
                raise serializers.ValidationError(
                    self.duplicate_message()
                ) from None

            raise

    @transaction.atomic
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)


# Hero Serializer
class HeroSerializer(SingletonModelSerializer):

    class Meta:
        model = Hero
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# Footer Serializer
class FooterSerializer(SingletonModelSerializer):

    class Meta:
        model = Footer
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    def validate_footer_links(self, value):

        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Footer links must be a JSON object."
            )

        return value


# Our Recommendations Serializer
class   OurRecommendationsSerializer(SingletonModelSerializer):

    products = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        required=True,
        allow_empty=False
    )

    product_details = ProductSerializer_forhome(
        source='products',
        many=True,
        read_only=True
    )

    class Meta:
        model = Our_Recommendations

        fields = [
            'id',
            'products',
            'product_details',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    def validate(self, attrs):

        attrs = super().validate(attrs)

        if self.instance is not None and 'products' not in attrs:

            if not self.instance.products.exists():
                raise serializers.ValidationError({
                    'products': 'At least one product is required.'
                })

        return attrs

class BrandStorySectionSerializer(SingletonModelSerializer):

    class Meta:
        model = BrandStorySection
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


class Our_Best_Seller_Serializer(SingletonModelSerializer):

    products = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        required=True
    )
    
    product_details = ProductSerializer_for_best_seller(
        source='products',
        read_only=True
    )

    class Meta:
        model = Our_best_seller

        fields = [
            'id',
            'products',
            'product_details',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


from Perfumes.serializers import ProductSerializer
class ProductDetailsSerializerForDiscoverMore(serializers.ModelSerializer):
    fragrance_families = FragranceFamilySerializer(
        many=True,
        read_only=True
    )
    picture=serializers.SerializerMethodField(
   
        read_only=True
    )
    def get_picture(self, obj):
        first_picture = obj.pictures.first()
        if first_picture:
            return ProductPictureSerializer(first_picture).data
        return None
    class Meta:
        model = Product
        exclude = [
         
            'ingredients',
            'mood',
            'benefits',
            'how_to_use',
            'best_selling',
            'new_arrival',
            'price',
            'size',
            'gender',
            
        ]

class DiscoverMoreSerializer(SingletonModelSerializer):

    # Accept product ID when creating/editing
    product = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        write_only=True
    )

    # Return product details when retrieving
    product_details = ProductDetailsSerializerForDiscoverMore(
        source='product',
        read_only=True,
    )

    class Meta:
        model = Discover_More_Section
        exclude = ['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]