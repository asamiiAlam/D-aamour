from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets, serializers
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination

from django_filters.rest_framework import DjangoFilterBackend
from django.db.models.deletion import ProtectedError

from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    BinouvitaCategory,
    BinouvitaConcern,
    BinouvitaIngredient,
    BinouvitaProduct,
    BinouvitaProductImages,
)

from .serializers import (
    BinouvitaCategorySerializer,
    BinouvitaConcernSerializer,
    BinouvitaIngredientSerializer,
    BinouvitaProductSerializer,
    BinouvitaProductImagesSerializer,
    BinouvitaProductSerializerForHome,
)


class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


class BinouvitaProductPagination(PageNumberPagination):
    page_size = 20


class BinouvitaCategoryViewSet(
    StaffOnlyWriteMixin,
    viewsets.ModelViewSet
):
    queryset = BinouvitaCategory.objects.all().order_by("id")
    serializer_class = BinouvitaCategorySerializer
   
    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError({
                "category": "This category is assigned to products."
            })


class BinouvitaConcernViewSet(
    StaffOnlyWriteMixin,
    viewsets.ModelViewSet
):
    queryset = BinouvitaConcern.objects.all().order_by("id")
    serializer_class = BinouvitaConcernSerializer



class BinouvitaIngredientViewSet(
    StaffOnlyWriteMixin,
    viewsets.ModelViewSet
):
    queryset = BinouvitaIngredient.objects.all().order_by("id")
    serializer_class = BinouvitaIngredientSerializer
   

    def perform_destroy(self, instance):

        if instance.products.exists():
            raise serializers.ValidationError({
                "ingredient": "This ingredient is assigned to products."
            })

        instance.delete()

class BinouvitaProductViewSet(
    StaffOnlyWriteMixin,
    viewsets.ModelViewSet
):

    serializer_class = BinouvitaProductSerializer
    pagination_class = BinouvitaProductPagination

    

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = [
        "category",
        "concerns",
        "ingredients",
        "is_active"
    ]

    search_fields = [
        "name",
        "description",
        "category__name",
        "concerns__name",
        "ingredients__name"
    ]

    ordering_fields = [
        "price",
        "name",
        "created_at",
        "id"
    ]

    ordering = ["-created_at", "-id"]

    def get_queryset(self):

        queryset = BinouvitaProduct.objects.select_related(
            "category"
        ).prefetch_related(
            "concerns",
            "ingredients",
            "images"
        )
        return queryset


class BinouvitaProductImagesViewSet(
    StaffOnlyWriteMixin,
    viewsets.ModelViewSet
):

    serializer_class = BinouvitaProductImagesSerializer
    

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["product"]
    def get_queryset(self):
        queryset = BinouvitaProductImages.objects.select_related(
            "product"
        ).all()
        return queryset

    def perform_destroy(self, instance):

        if instance.product.images.count() <= 1:
            raise serializers.ValidationError({
                "image": "A product must have at least one image."
            })

        instance.delete()


class BionuvitaProductsForHomeViewSet(
    StaffOnlyWriteMixin,
    viewsets.ReadOnlyModelViewSet
):
    serializer_class = BinouvitaProductSerializerForHome
    pagination_class = BinouvitaProductPagination

    def get_queryset(self):

        queryset = BinouvitaProduct.objects.select_related(
            "category"
        ).prefetch_related(
            "concerns",
            "ingredients",
            "images"
        ).filter(
            is_active=True
        ).order_by("-created_at", "-id")

        return queryset


