from django.shortcuts import render
from rest_framework import generics, generics, viewsets

from .models import BrandStorySection, Hero,Footer,Our_Recommendations, Our_best_seller
from .serializers import BrandStorySectionSerializer, HeroSerializer,FooterSerializer, Our_Best_Seller_Serializer, OurRecommendationsSerializer
from django.shortcuts import get_object_or_404
# Create your views here.
class HeroViewSet(generics.ListCreateAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer


class FooterViewSet(generics.ListCreateAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer

class HeroDetailView(generics.RetrieveUpdateAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer
    def get_object(self):
            obj=get_object_or_404(self.queryset, singleton=True)
            return obj

class FooterDetailView(generics.RetrieveUpdateAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer
    def get_object(self):
        obj=get_object_or_404(self.queryset, singleton=True)
        return obj



class OurRecommendationsViewSet(generics.ListCreateAPIView):
    queryset = Our_Recommendations.objects.all()
    serializer_class = OurRecommendationsSerializer



class OurRecommendationsDetailView(generics.RetrieveUpdateAPIView):
    queryset = Our_Recommendations.objects.prefetch_related('products').all()
    serializer_class = OurRecommendationsSerializer
    def get_object(self):
            obj=get_object_or_404(self.queryset, singleton=True)
            return obj




class BrandStorySectionViewSet(generics.ListCreateAPIView):
    queryset = BrandStorySection.objects.all()
    serializer_class = BrandStorySectionSerializer


class BrandStorySectionDetailView(generics.RetrieveUpdateAPIView):
    queryset = BrandStorySection.objects.all()
    serializer_class = BrandStorySectionSerializer
    def get_object(self):
            obj=get_object_or_404(self.queryset, singleton=True)
            return obj



class Our_Best_SellerViewSet(generics.ListCreateAPIView):
    queryset = Our_best_seller.objects.all()
    serializer_class = Our_Best_Seller_Serializer


class Our_Best_SellerDetailView(generics.RetrieveUpdateAPIView):
    queryset = Our_best_seller.objects.all()
    serializer_class = Our_Best_Seller_Serializer
    def get_object(self):
            obj=get_object_or_404(self.queryset, singleton=True)
            return obj