from django.db import transaction
from django.db.models import Count, Prefetch, Q
from rest_framework import serializers, viewsets
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework import generics
from Daamour.permissions import IsStaffOrReadOnly

# import django pagination
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class StandardPagination(PageNumberPagination):
    page_size = 20


from .models import (
    ContactFAQ,
    ContactPage,
    ProductFeatures,
    BrandPhilosophy,
    BrandStoryHero,
    BrandGlobalStandards,
    BrandTechnology,
    Category,
    BrandMissionVision,
    Certification,
    ContactSubmission,
    DisplayIngredients,
    FAQPicture,
    Gallery,
    GalleryImage,
    GFORSFooter,
    Hero,
    Ingredients,
    OurBestSellers,
    OurStoryHome,
    Product,
    ProductCollectionPage,
    ProductDetailedBenefits,
    ProductPicture,
    ProductVariant,
    RoundTable,
    SeeIngrediens,
    ShapingTheFuture,
    SkinCareRoutine,
    Store,
    SystemOfCare,
    ContactSubmissionForm,
    Sustainability,
)

from .serializers import (
    ContactFAQSerializer,
    ContactPageSerializer,
    ProductFeaturesSerializer,
    BrandPhilosophySerializer,
    ContactSubmissionFormSerializer,
    BrandStoryHeroSerializer,
    BrandTechnologySerializer,
    CategorySerializer,
    ContactSubmissionFormEditSerializer,
    ProductForHomeSerializer,
    CertificationSerializer,
    ContactSubmissionSerializer,
    DisplayIngredientSerializer,
    FAQPictureSerializer,
    GalleryImageSerializer,
    GallerySerializer,
    GFORSFooterSerializer,
    HeroSerializer,
    IngredientsSerializer,
    OurBestSellersSerializer,
    OurStoryHomeSerializer,
    ProductCollectionPageSerializer,
    ProductDetailedBenefitsSerializer,
    ProductPictureSerializer,
    ProductSerializer,
    ProductVariantSerializer,
    RoundTableSerializer,
    SeeIngrediensSerializer,
    ShapingTheFutureSerializer,
    SkinCareRoutineSerializer,
    StoreSerializer,
    SystemOfCareSerializer,
    BrandMissionVisionSerializer,
    SustainabilitySerializer,
    BrandGlobalStandardsSerializer,
)

# ============================================================
# 1. STORE
# ============================================================


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all().order_by("-id")
    serializer_class = StoreSerializer
    permission_classes = [IsStaffOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "store_type",
    ]

    search_fields = [
        "name",
        "description",
    ]

    ordering_fields = [
        "id",
        "name",
    ]

    ordering = ["-id"]


# ============================================================
# 2. CATEGORY
# ============================================================


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("-id")
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "name",
    ]

    ordering_fields = [
        "id",
        "name",
        "product_count",
    ]

    ordering = ["-id"]


# ============================================================
# 4. INGREDIENTS
# ============================================================


class IngredientsViewSet(viewsets.ModelViewSet):
    queryset = Ingredients.objects.all().order_by("-id")
    serializer_class = IngredientsSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "name",
        "description",
        "Skin_Role",
    ]

    ordering_fields = [
        "id",
        "name",
    ]

    ordering = ["-id"]


# ============================================================
# 5. PRODUCTS
# ============================================================


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = StandardPagination

    queryset = Product.objects.select_related("category").prefetch_related(
        "ingredients",
        "shops",
        "pictures",
        "variants",
    )
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "category",
        "ingredients",
        "shops",
        "is_active",
    ]

    search_fields = [
        "name",
        "description",
        "category__name",
        "ingredients__name",
    ]

    ordering_fields = [
        "id",
        "name",
        "created_at",
        "updated_at",
    ]

    ordering = ["-id"]


# ============================================================
# 6. PRODUCTS FOR HOME PAGE
# ============================================================


class GetProductsForHomeViewSet(viewsets.ModelViewSet):
    serializer_class = ProductForHomeSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = StandardPagination
    http_method_names = ["get", "head", "options"]

    queryset = (
        Product.objects.filter(is_active=True)
        .select_related("category")
        .prefetch_related(
            "ingredients",
            "shops",
            "variants",
            Prefetch(
                "pictures",
                queryset=ProductPicture.objects.order_by("id")[:1],
                to_attr="first_picture",
            ),
        )
    )
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "category",
        "ingredients",
        "shops",
    ]

    search_fields = [
        "name",
        "description",
        "category__name",
        "ingredients__name",
    ]

    ordering_fields = [
        "id",
        "name",
        "created_at",
        "updated_at",
    ]

    ordering = ["-id"]


# ============================================================
# 7. PRODUCT VARIANTS
# ============================================================


class ProductVariantViewSet(viewsets.ModelViewSet):
    queryset = ProductVariant.objects.select_related("product").order_by(
        "product_id", "price"
    )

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

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "product",
        "size",
        "size_unit",
        "is_active",
        "stock",
    ]

    search_fields = [
        "product__name",
        "size",
    ]

    ordering_fields = [
        "id",
        "price",
        "stock",
        "created_at",
        "updated_at",
    ]

    ordering = ["product_id", "price", "id"]


# ============================================================
# Get ALL variants of a product
# ============================================================


class GetAllVariantsOfAProductView(generics.ListAPIView):

    serializer_class = ProductVariantSerializer

    permission_classes = [AllowAny]

    pagination_class = None

    def get_queryset(self):

        product_id = self.kwargs["product_id"]

        return ProductVariant.objects.filter(product_id=product_id).order_by("id")


# ============================================================
# 8. PRODUCT PICTURES
# ============================================================


class ProductPictureViewSet(viewsets.ModelViewSet):
    queryset = ProductPicture.objects.select_related("product").order_by("id")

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

    filter_backends = [
        DjangoFilterBackend,
    ]

    filterset_fields = [
        "product",
    ]


# ============================================================
# 8. PRODUCT PICTURES
# ============================================================


class GetAllProductPicturesOfAProductView(generics.ListAPIView):

    serializer_class = ProductPictureSerializer

    permission_classes = [AllowAny]

    pagination_class = None

    def get_queryset(self):

        product_id = self.kwargs["product_id"]

        return ProductPicture.objects.filter(product_id=product_id).order_by("id")


# ============================================================
# 9. OUR BEST SELLERS
# ============================================================


class OurBestSellersViewSet(viewsets.ModelViewSet):

    queryset = OurBestSellers.objects.prefetch_related(
        Prefetch(
            "products",
            queryset=Product.objects.select_related("category").prefetch_related(
                "pictures",
                "variants",
            ),
        )
    )

    serializer_class = OurBestSellersSerializer
    permission_classes = [IsStaffOrReadOnly]


# ============================================================
# 10. GFORS FOOTER
# ============================================================


class GFORSFooterViewSet(viewsets.ModelViewSet):
    queryset = GFORSFooter.objects.all()
    serializer_class = GFORSFooterSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 11. ROUND TABLE
# ============================================================


class RoundTableViewSet(viewsets.ModelViewSet):
    queryset = RoundTable.objects.all().order_by("id")
    serializer_class = RoundTableSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 12. HERO
# ============================================================


class HeroViewSet(viewsets.ModelViewSet):
    queryset = Hero.objects.prefetch_related("round_tables")
    serializer_class = HeroSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 13. SEE INGREDIENTS
# ============================================================


class SeeIngrediensViewSet(viewsets.ModelViewSet):
    queryset = SeeIngrediens.objects.prefetch_related("ingredients").order_by("id")

    serializer_class = SeeIngrediensSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 14. SKIN CARE ROUTINE
# ============================================================


class SkinCareRoutineViewSet(viewsets.ModelViewSet):
    queryset = SkinCareRoutine.objects.all()
    serializer_class = SkinCareRoutineSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 15. DISPLAY INGREDIENTS
# ============================================================


class DisplayIngredientsViewSet(viewsets.ModelViewSet):
    queryset = DisplayIngredients.objects.prefetch_related("ingredients").order_by("id")

    serializer_class = DisplayIngredientSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 16. OUR STORY HOME
# ============================================================


class OurStoryHomeViewSet(viewsets.ModelViewSet):
    queryset = OurStoryHome.objects.all()
    serializer_class = OurStoryHomeSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 17. PRODUCT COLLECTION PAGE
# ============================================================


class ProductCollectionPageViewSet(viewsets.ModelViewSet):

    queryset = ProductCollectionPage.objects.all()

    serializer_class = ProductCollectionPageSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None


# ============================================================
# 18. FAQ PICTURES
# ============================================================


class FAQPictureViewSet(viewsets.ModelViewSet):
    queryset = FAQPicture.objects.all().order_by("id")
    serializer_class = FAQPictureSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 19. SHAPING THE FUTURE
# ============================================================


class ShapingTheFutureViewSet(viewsets.ModelViewSet):
    queryset = ShapingTheFuture.objects.all()
    serializer_class = ShapingTheFutureSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 20. SYSTEM OF CARE
# ============================================================


class SystemOfCareViewSet(viewsets.ModelViewSet):
    queryset = SystemOfCare.objects.all()
    serializer_class = SystemOfCareSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 21. CERTIFICATIONS
# ============================================================


class CertificationViewSet(viewsets.ModelViewSet):
    queryset = Certification.objects.all().order_by("-id")
    serializer_class = CertificationSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "certification_name",
        "certification_description",
    ]

    ordering_fields = [
        "id",
        "certification_name",
        "created_at",
    ]

    ordering = ["-id"]


# ============================================================
# 22. PRODUCT DETAILS
# ============================================================


class ProductDetailedBenefitsViewSet(viewsets.ModelViewSet):
    queryset = ProductDetailedBenefits.objects.select_related(
        "product"
    ).prefetch_related("certifications")

    serializer_class = ProductDetailedBenefitsSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = StandardPagination


# ============================================================
# 23. GALLERY
# ============================================================


class GalleryViewSet(viewsets.ModelViewSet):
    queryset = Gallery.objects.prefetch_related("images")

    serializer_class = GallerySerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 24. GALLERY IMAGES
# ============================================================


class GalleryImageViewSet(viewsets.ModelViewSet):
    queryset = GalleryImage.objects.select_related("gallery").order_by("order")

    serializer_class = GalleryImageSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None
    filter_backends = [
        filters.OrderingFilter,
    ]

    ordering_fields = [
        "id",
        "order",
        "created_at",
    ]

    ordering = ["order"]


# ============================================================
# 25. BRAND STORY HERO
# ============================================================


class BrandStoryHeroViewSet(viewsets.ModelViewSet):
    queryset = BrandStoryHero.objects.all()
    serializer_class = BrandStoryHeroSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 26. BRAND PHILOSOPHY
# ============================================================


class BrandPhilosophyViewSet(viewsets.ModelViewSet):
    queryset = BrandPhilosophy.objects.all()
    serializer_class = BrandPhilosophySerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 27. BRAND TECHNOLOGY
# ============================================================


class BrandTechnologyViewSet(viewsets.ModelViewSet):
    queryset = BrandTechnology.objects.all()
    serializer_class = BrandTechnologySerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# 28. CONTACT SUBMISSIONS
# Public users can submit a message.
# Only staff can list or retrieve submitted messages.
# ============================================================


class ContactSubmissionViewSet(viewsets.ModelViewSet):
    queryset = ContactSubmission.objects.all().order_by("-created_at")
    serializer_class = ContactSubmissionSerializer
    pagination_class = None
    permission_classes = [IsStaffOrReadOnly]


class ContactFormSubmissionViewSet(generics.CreateAPIView):
    queryset = ContactSubmissionForm.objects.all()

    serializer_class = ContactSubmissionFormSerializer
    pagination_class = None
    permission_classes = [AllowAny]


class ContactFormAdminViewSet(viewsets.ModelViewSet):

    queryset = ContactSubmissionForm.objects.all().order_by("-id")

    serializer_class = ContactSubmissionFormEditSerializer

    permission_classes = [IsAdminUser]

    pagination_class = StandardPagination

    http_method_names = ["get", "put", "patch", "head", "options"]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "is_read",
    ]

    search_fields = [
        "full_name",
        "email",
        "contact_number",
        "subject",
        "message",
    ]

    ordering_fields = [
        "id",
        "full_name",
        "created_at",
        "updated_at",
    ]

    ordering = ["-created_at", "-id"]


class MissionVisionViewSet(viewsets.ModelViewSet):
    queryset = BrandMissionVision.objects.all()
    serializer_class = BrandMissionVisionSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class = None


# ============================================================
# SUSTAINABILITY VIEWSET
# ============================================================


class SustainabilityViewSet(viewsets.ModelViewSet):

    queryset = Sustainability.objects.all()

    serializer_class = SustainabilitySerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None


# ============================================================
# BRAND GLOBAL STANDARDS VIEWSET
# ============================================================


class BrandGlobalStandardsViewSet(viewsets.ModelViewSet):

    queryset = BrandGlobalStandards.objects.prefetch_related("certifications")

    serializer_class = BrandGlobalStandardsSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None


# ============================================================
# PRODUCT FEATURES VIEWSET
# ============================================================


class ProductFeaturesViewSet(viewsets.ModelViewSet):

    queryset = ProductFeatures.objects.select_related("product").order_by("id")

    serializer_class = ProductFeaturesSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "product",
    ]

    search_fields = [
        "product__name",
        "feature_title",
        "feature_description",
    ]

    ordering_fields = [
        "id",
        "feature_title",
        "product__name",
    ]

    ordering = ["id"]


class ALlFeaturesOfAProductView(generics.ListAPIView):

    serializer_class = ProductFeaturesSerializer

    permission_classes = [AllowAny]

    pagination_class = None

    def get_queryset(self):

        product_id = self.kwargs["product_id"]

        return ProductFeatures.objects.filter(product_id=product_id).order_by("id")


# ============================================================
# ALL CERTIFICATIONS OF A PRODUCT
# ============================================================


class AllCertificationsOfAProductViewSet(generics.ListAPIView):

    serializer_class = CertificationSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        product_id = self.kwargs["product_id"]

        return Certification.objects.filter(
            product_certifications__product_id=product_id
        ).distinct()


# ============================================================
# Details Of A Product
# ============================================================


class ProductDetailedBenefitsByProductView(generics.RetrieveUpdateDestroyAPIView):

    queryset = ProductDetailedBenefits.objects.select_related(
        "product"
    ).prefetch_related("certifications")

    serializer_class = ProductDetailedBenefitsSerializer
    permission_classes = [IsStaffOrReadOnly]

    lookup_field = "product_id"


# ============================================================
# Contact FAQ VIEWSET
# ============================================================


class ContactFAQViewSet(viewsets.ModelViewSet):

    queryset = ContactFAQ.objects.all()

    serializer_class = ContactFAQSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "question",
        "answer",
    ]

    ordering_fields = [
        "id",
        "order",
        "question",
    ]

    ordering = ["order"]


class ContactPageViewSet(viewsets.ModelViewSet):

    queryset = ContactPage.objects.all()

    serializer_class = ContactPageSerializer

    permission_classes = [IsStaffOrReadOnly]

    pagination_class = None
