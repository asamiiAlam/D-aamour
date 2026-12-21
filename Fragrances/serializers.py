from rest_framework import serializers
from Perfumes.models import Product, FragranceFamily
from Perfumes.serializers import FragranceFamilySerializer
from .models import Every_Scent_Begins_With_A_Feeling, Find_The_Character_That_Speaks_For_You, FragrancePageHero,First_Impression, Notes

from django.db import transaction
from django.db import IntegrityError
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


class FragrancePageHeroSerializer(SingletonModelSerializer):

    class Meta:
        model = FragrancePageHero

        exclude = ['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]



class First_ImpressionSerializer(serializers.ModelSerializer):

    class Meta:
        model = First_Impression
        exclude=['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]





class NotesSerializer(serializers.ModelSerializer):

    fragrance_families = FragranceFamilySerializer(
        many=True,
        read_only=True
    )

    fragrance_family_ids = serializers.PrimaryKeyRelatedField(
        queryset=FragranceFamily.objects.all(),
        many=True,
        write_only=True,
        source='fragrance_families',
        required=False
    )

    class Meta:
        model = Notes
        fields = [
            'id',
            'title',
            'description',
            'fragrance_families',
            'fragrance_family_ids',
            'image',
            'created_at',
            'updated_at',
            'image_title'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]





from Perfumes.models import Product, FragranceFamily
from Perfumes.serializers import  FragranceFamilySerializer
class Product_serializer_for_every_scent_begins_with_a_feeling(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'price',
            'mood',
            'description',
            'signature_notes'

        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

class Every_Scent_Begins_With_A_FeelingSerializer(serializers.ModelSerializer):
    Products = Product_serializer_for_every_scent_begins_with_a_feeling(many=True, read_only=True, source='products')
    
    class Meta:
        model = Every_Scent_Begins_With_A_Feeling
        exclude=['singleton','products']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]




#find the characters that speak for you

class Product_serializer_for_find_the_character_that_speaks_for_you(serializers.ModelSerializer):
    fragrance_families = FragranceFamilySerializer(many=True, read_only=True)
    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'price',
            'mood',
            'description',
            'signature_notes',
            'fragrance_families'

        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
class Find_The_Character_That_Speaks_For_YouSerializer(serializers.ModelSerializer):
        product_1_details = Product_serializer_for_find_the_character_that_speaks_for_you(read_only=True, source='product_1')
        product_2_details = Product_serializer_for_find_the_character_that_speaks_for_you(read_only=True, source='product_2')
        product_3_details = Product_serializer_for_find_the_character_that_speaks_for_you(read_only=True, source='product_3')
        class Meta:
    
            model = Find_The_Character_That_Speaks_For_You
            exclude=['singleton']

            read_only_fields = [
                'id',
                'created_at',
                'updated_at'
            ]
from Perfumes.serializers import ProductPictureSerializer
class product_serializer_for_Every_Scent_Begins_With_A_FeelingSerializer(serializers.ModelSerializer):
    images=ProductPictureSerializer(many=True, read_only=True, source='pictures')
    class Meta:
        model = Product
        fields = [
            'id',
            'name',

            'mood',
            'description',
            'signature_notes',
            'images',

            

        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
class Every_Scent_Begins_With_A_FeelingSerializer(serializers.ModelSerializer):
        products_details = product_serializer_for_Every_Scent_Begins_With_A_FeelingSerializer(many=True, read_only=True, source='products')
        class Meta:
    
            model = Every_Scent_Begins_With_A_Feeling
            exclude=['singleton']

            read_only_fields = [
                'id',
                'created_at',
                'updated_at'
            ]