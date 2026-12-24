from django.db import transaction
from django.db.models import Prefetch
from django.db.models import Count, Q
from rest_framework import viewsets, serializers

from Contact import models
from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    ContactSubmission,
    OurBestSellers,
    Store,
    Category,
    Ingredients,
    Product,
    ProductVariant,
    ProductPicture,
    GFORSFooter,
    RoundTable,
    Hero,
)

from .serializers import (
    ContactSubmissionSerializer,
    StoreSerializer,
    CategorySerializer,
    IngredientsSerializer,
    ProductSerializer,
    ProductVariantSerializer,
    ProductPictureSerializer,
    GFORSFooterSerializer,
    RoundTableSerializer,
    HeroSerializer,
    OurBestSellersSerializer,
    CategoryWithCountSerializer
)

# ============================================================
# 1. STORE VIEWSET
# ============================================================


class StoreViewSet(viewsets.ModelViewSet):

    queryset = Store.objects.all().order_by("-id")

    serializer_class = StoreSerializer

    permission_classes = [IsStaffOrReadOnly]


# ============================================================
# 2. CATEGORY VIEWSET
# ============================================================


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all().order_by("-id")

    serializer_class = CategorySerializer

    permission_classes = [IsStaffOrReadOnly]


# ============================================================
# 3. INGREDIENTS VIEWSET
# ============================================================


class IngredientsViewSet(viewsets.ModelViewSet):

    queryset = Ingredients.objects.all().order_by("-id")

    serializer_class = IngredientsSerializer

    permission_classes = [IsStaffOrReadOnly]


# ============================================================
# 4. PRODUCT VIEWSET
# ============================================================


class ProductViewSet(viewsets.ModelViewSet):

    serializer_class = ProductSerializer

    permission_classes = [IsStaffOrReadOnly]

    queryset = Product.objects.select_related("category").prefetch_related(
        "ingredients",
        "shops",
        "pictures",
    )

    def get_queryset(self):

        queryset = super().get_queryset()

        return queryset.filter(is_active=True).prefetch_related(
            Prefetch("variants", queryset=ProductVariant.objects.filter(is_active=True))
        )


# ============================================================
# 5. PRODUCT VARIANT VIEWSET
# ============================================================
class GetProductsForHomeViewSet(viewsets.ModelViewSet):

    serializer_class = ProductSerializer

    permission_classes = [IsStaffOrReadOnly]

    queryset = Product.objects.select_related("category").prefetch_related(
        "ingredients",
        "shops",
        Prefetch(
            "pictures",
            queryset=ProductPicture.objects.filter(is_active=True)[
                :1
            ],  # Limit to one picture per product
        ),
    )


class ProductVariantViewSet(viewsets.ModelViewSet):

    queryset = ProductVariant.objects.select_related("product")

    serializer_class = ProductVariantSerializer

    permission_classes = [IsStaffOrReadOnly]

    def perform_update(self, serializer):

        instance = serializer.instance

        product = serializer.validated_data.get("product", instance.product)

        if product.pk != instance.product_id:
            raise serializers.ValidationError(
                {"product": "A variant cannot be moved to another product."}
            )

        serializer.save()

    @transaction.atomic
    def perform_destroy(self, instance):

        Product.objects.select_for_update().get(pk=instance.product_id)

        has_other_variants = (
            ProductVariant.objects.filter(product_id=instance.product_id)
            .exclude(pk=instance.pk)
            .exists()
        )

        if not has_other_variants:
            raise serializers.ValidationError(
                {"variant": "A product must have at least one variant."}
            )

        instance.delete()


# ============================================================
# 6. PRODUCT PICTURE VIEWSET
# ============================================================


class ProductPictureViewSet(viewsets.ModelViewSet):

    queryset = ProductPicture.objects.select_related("product")

    serializer_class = ProductPictureSerializer

    permission_classes = [IsStaffOrReadOnly]

    def perform_update(self, serializer):

        instance = serializer.instance

        product = serializer.validated_data.get("product", instance.product)

        if product.pk != instance.product_id:
            raise serializers.ValidationError(
                {"product": "An image cannot be moved to another product."}
            )

        serializer.save()

    @transaction.atomic
    def perform_destroy(self, instance):

        Product.objects.select_for_update().get(pk=instance.product_id)

        has_other_pictures = (
            ProductPicture.objects.filter(product_id=instance.product_id)
            .exclude(pk=instance.pk)
            .exists()
        )

        if not has_other_pictures:
            raise serializers.ValidationError(
                {"image": "A product must have at least one image."}
            )

        instance.delete()


# ============================================================
# 7. GFORS FOOTER VIEWSET
# ============================================================


class GFORSFooterViewSet(viewsets.ModelViewSet):

    queryset = GFORSFooter.objects.all()

    serializer_class = GFORSFooterSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None


# ============================================================
# 8. ROUND TABLE VIEWSET
# ============================================================


class RoundTableViewSet(viewsets.ModelViewSet):

    queryset = RoundTable.objects.all().order_by("id")

    serializer_class = RoundTableSerializer

    permission_classes = [IsStaffOrReadOnly]


# ============================================================
#  HERO VIEWSET
# ============================================================


class HeroViewSet(viewsets.ModelViewSet):

    queryset = Hero.objects.prefetch_related("round_tables")

    serializer_class = HeroSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None


# ============================================================
# contact submission viewset
# ============================================================
class ContactSubmissionViewSet(viewsets.ModelViewSet):

    queryset = ContactSubmission.objects.all().order_by("-id")

    serializer_class = ContactSubmissionSerializer

    permission_classes = [IsStaffOrReadOnly]


# ============================================================
# Category With Count
# ============================================================

class CategoryWithCountViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.annotate(
        product_count=Count(
            "products",
            filter=Q(products__is_active=True)
        )
    )

    serializer_class = CategoryWithCountSerializer

    permission_classes = [IsStaffOrReadOnly]



class OurBestSellersViewSet(viewsets.ModelViewSet):

    queryset = OurBestSellers.objects.prefetch_related(
        Prefetch(
            "products",
            queryset=Product.objects.filter(is_active=True).prefetch_related(
                Prefetch(
                    "pictures",
                    queryset=ProductPicture.objects.filter(is_active=True)[:1],
                )
            ),
        )
    )

    serializer_class = OurBestSellersSerializer

    permission_classes = [IsStaffOrReadOnly]