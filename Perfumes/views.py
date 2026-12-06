from django.shortcuts import render

# Create your views here.
from . models import FragranceFamily,Product
from .serializers import FragranceFamilySerializer, ProductPictureSerializer,ProductSerializer
from rest_framework import generics, viewsets
from rest_framework.parsers import MultiPartParser, FormParser

class FragranceFamilyViewSet(generics.ListCreateAPIView):
    queryset = FragranceFamily.objects.all()
    serializer_class = FragranceFamilySerializer


class ProductViewSet(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    parser_classes=[MultiPartParser, FormParser]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


