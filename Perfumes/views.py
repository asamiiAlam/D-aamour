from Daamour.permissions import IsStaffOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter,SearchFilter

# Create your views here.
from .models import (
    Discover_Layer_pictures,
    FragranceFamily,
    Ingredient,
    Product,
    Product_Impression_Section,
    Product_Pictures,
    ProductFragranceLayer,
)
from .serializers import (
    DiscoverLayer_pic_Serializer,
    FragranceFamilySerializer,
    FragranceLayerSerializer,
    IngredientSerializer,
    Product_Impression_Section_Serializer,
    ProductPictureSerializer,
    ProductSerializer,
    ProductSerializer_forhome,
)
from rest_framework import generics, serializers
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    page_size = 20


class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


class FragranceFamilyViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = FragranceFamily.objects.all()
    serializer_class = FragranceFamilySerializer
    filter_backends = [DjangoFilterBackend,  SearchFilter]

    search_fields = ["name", "description"]
    


class FragranceFamilyDetailView(
    StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView
):
    queryset = FragranceFamily.objects.all()
    serializer_class = FragranceFamilySerializer


class ProductViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = Product.objects.prefetch_related(
        "fragrance_families", "pictures","ingredients"
    ).order_by("id")
    serializer_class = ProductSerializer
    pagination_class = StandardPagination
    parser_classes = [MultiPartParser, FormParser]
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_fields = ["fragrance_families", "gender", "best_selling", "new_arrival"]
    ordering_fields = ["price", "created_at"]
    search_fields = ["name", "description", "fragrance_families__name"]

    ordering = ["-best_selling", "-new_arrival", "-created_at"]


class ProductDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.prefetch_related("fragrance_families", "pictures","ingredients").all()
    serializer_class = ProductSerializer


class ProductPictureViewSet(StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Product_Pictures.objects.all()
    serializer_class = ProductPictureSerializer
    parser_classes = [MultiPartParser, FormParser]
    def perform_destroy(self, instance):

        has_other_pictures = Product_Pictures.objects.filter(
            product_id=instance.product_id
        ).exclude(
            pk=instance.pk
        ).exists()

        if not has_other_pictures:
            raise serializers.ValidationError(
                {"image": "A product must have at least one picture."}
            )

        instance.delete()


# all images of a product
class ProductPicturesListView(StaffOnlyWriteMixin, generics.ListAPIView):
    serializer_class = ProductPictureSerializer

    def get_queryset(self):
        product_id = self.kwargs["pk"]
        return Product_Pictures.objects.filter(product_id=product_id)


class Find_Similar_Products(StaffOnlyWriteMixin, generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        product_id = self.kwargs["pk"]
        product = get_object_or_404(Product, id=product_id)
        fragrance_families = product.fragrance_families.all()
        price = product.price
        return (
            Product.objects.filter(
                fragrance_families__in=fragrance_families, price__lte=price
            )
            .exclude(id=product_id)
            .prefetch_related("fragrance_families", "pictures","ingredients")
            .distinct()[:3]
        )


# Get Fragrance Layers of a product
class ProductFragranceLayerViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    serializer_class = FragranceLayerSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        product_id = self.kwargs["pk"]
        return ProductFragranceLayer.objects.filter(product_id=product_id)

    def perform_create(self, serializer):
        product_id = self.kwargs["pk"]
        product = get_object_or_404(Product, pk=product_id)
        serializer.save(product=product)


class ProductFragranceLayerDetailView(
    StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView
):
    queryset = ProductFragranceLayer.objects.all()
    serializer_class = FragranceLayerSerializer
    parser_classes = [MultiPartParser, FormParser]


class DiscoverLayer_pic_ListView(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    serializer_class = DiscoverLayer_pic_Serializer

    def get_queryset(self):
        product_id = self.kwargs["pk"]
        return Discover_Layer_pictures.objects.select_related(
        "product"
        ).filter(product_id=product_id)
    def perform_create(self, serializer):
        product_id = self.kwargs["pk"]
        product = get_object_or_404(Product, pk=product_id)
        if Discover_Layer_pictures.objects.filter(product=product).exists():
            raise serializers.ValidationError(
                "Only one Discover Layer picture is allowed per product."
            )
        serializer.save(product=product)


class DiscoverLayer_pic_DetailView(
    StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView
):
    queryset = Discover_Layer_pictures.objects.select_related("product")
    serializer_class = DiscoverLayer_pic_Serializer
    parser_classes = [MultiPartParser, FormParser]
    lookup_field = "product_id"
    lookup_url_kwarg = "pk"


class Get_Fragrance_family_Data(StaffOnlyWriteMixin, APIView):

    def get(self, request, pk):

        product = get_object_or_404(Product, id=pk)

        fragrance_families = product.fragrance_families.all()

        serializer = FragranceFamilySerializer(fragrance_families, many=True)

        return Response(
            {
                "product_id": product.id,
                "product_name": product.name,
                "fragrance_families": serializer.data,
            }
        )


# Get_products_for_home
from django.db.models import Prefetch
class Get_Products_for_home(StaffOnlyWriteMixin, generics.ListAPIView):

    serializer_class = ProductSerializer_forhome
    pagination_class=StandardPagination

    queryset = Product.objects.prefetch_related(
        Prefetch(
            "pictures",
            queryset=Product_Pictures.objects.order_by("id")[:1],
            to_attr="pics"
        ), "ingredients"
    ).order_by("id")
    filterset_fields = ["fragrance_families", "gender", "best_selling", "new_arrival"]
    ordering_fields = ["price", "created_at"]

    ordering = ["-best_selling", "-new_arrival", "-created_at"]


# product_impression_picture
class ProductImpression_SectionView(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = Product_Impression_Section.objects.all()
    serializer_class = Product_Impression_Section_Serializer
    parser_classes = [MultiPartParser, FormParser]


class ProductImpression_SectionViewDetail(
    StaffOnlyWriteMixin, generics.RetrieveUpdateDestroyAPIView
):
    queryset = Product_Impression_Section.objects.all()
    serializer_class = Product_Impression_Section_Serializer
    parser_classes = [MultiPartParser, FormParser]


# Ingredient Serializer
class Ingredientviews(generics.ListCreateAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    search_fields = ["name", "description"]


class IngredientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
