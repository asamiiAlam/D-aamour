from rest_framework import generics
from django.shortcuts import get_object_or_404
from django.db.models import Prefetch
from Perfumes.models import Product, Product_Pictures
from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    BrandStorySection,
    Hero,
    Footer,
    Our_Recommendations,
    Our_best_seller,
    Discover_More_Section,
)

from .serializers import (
    BrandStorySectionSerializer,
    HeroSerializer,
    FooterSerializer,
    Our_Best_Seller_Serializer,
    OurRecommendationsSerializer,
    DiscoverMoreSerializer,
)


# Reusable permission
class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


# HERO
class HeroViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer
    pagination_class = None


class HeroDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj


# FOOTER
class FooterViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer
    pagination_class = None


class FooterDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj


# OUR RECOMMENDATIONS
class OurRecommendationsViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = queryset = Our_Recommendations.objects.prefetch_related(
        Prefetch(
            "products",
            queryset=Product.objects.prefetch_related(
                "ingredients",
                Prefetch(
                    "pictures",
                    queryset=Product_Pictures.objects.order_by("id")[:1],
                    to_attr="pics",
                ),
            ),
        )
    )
    serializer_class = OurRecommendationsSerializer
    pagination_class = None


class OurRecommendationsDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView):
    queryset = queryset = Our_Recommendations.objects.prefetch_related(
        Prefetch(
            "products",
            queryset=Product.objects.prefetch_related(
                "ingredients",
                Prefetch(
                    "pictures",
                    queryset=Product_Pictures.objects.order_by("id")[:1],
                    to_attr="pics",
                ),
            ),
        )
    )
    serializer_class = OurRecommendationsSerializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj


# BRAND STORY
class BrandStorySectionViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = BrandStorySection.objects.all()
    serializer_class = BrandStorySectionSerializer
    pagination_class = None


class BrandStorySectionDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView):
    queryset = BrandStorySection.objects.all()
    serializer_class = BrandStorySectionSerializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj


# OUR BEST SELLER
class Our_Best_SellerViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = queryset = Our_best_seller.objects.select_related(
        "products"
    ).prefetch_related(
        "products__fragrance_layers",
        Prefetch(
            "products__pictures",
            queryset=Product_Pictures.objects.order_by("id")[:1],
            to_attr="first_pictures",
        ),
    )
    serializer_class = Our_Best_Seller_Serializer
    pagination_class = None


class Our_Best_SellerDetailView(StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView):
    queryset = Our_best_seller.objects.all()
    serializer_class = Our_Best_Seller_Serializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj


# discover more section
class DiscoverMoreSectionViewSet(StaffOnlyWriteMixin, generics.ListCreateAPIView):
    queryset = Discover_More_Section.objects.select_related("product").prefetch_related(
        "product__fragrance_families",
        "product__ingredients",
        Prefetch(
            "product__pictures",
            queryset=Product_Pictures.objects.order_by("id")[:1],
            to_attr="first_pictures",
        ),
    )
    serializer_class = DiscoverMoreSerializer
    pagination_class = None


class DiscoverMoreSectionDetailView(
    StaffOnlyWriteMixin, generics.RetrieveUpdateAPIView
):
    queryset = Discover_More_Section.objects.select_related("product").prefetch_related(
        "product__fragrance_families",
        "product__ingredients",
        Prefetch(
            "product__pictures",
            queryset=Product_Pictures.objects.order_by("id")[:1],
            to_attr="first_pictures",
        ),
    )
    serializer_class = DiscoverMoreSerializer

    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), singleton=True)

        self.check_object_permissions(self.request, obj)
        return obj
