from django.shortcuts import render

# Create your views here.
from . models import Discover_Layer_pictures, FragranceFamily,Product,Product_Pictures, ProductFragranceLayer
from .serializers import DiscoverLayer_pic_Serializer, FragranceFamilySerializer,  FragranceLayerSerializer, ProductPictureSerializer,ProductSerializer
from rest_framework import generics, serializers, viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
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



class ProductPictureViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product_Pictures.objects.all()
    serializer_class = ProductPictureSerializer
    parser_classes=[MultiPartParser, FormParser]
 

#all images of a product
class ProductPicturesListView(generics.ListAPIView):
    serializer_class = ProductPictureSerializer

    def get_queryset(self):
        product_id = self.kwargs['pk']
        return Product_Pictures.objects.filter(product_id=product_id)


class Find_Similar_Products(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        product_id = self.kwargs['pk']
        product = Product.objects.get(id=product_id)
        fragrance_families = product.fragrance_families.all()
        price=product.price
        return Product.objects.filter(fragrance_families__in=fragrance_families, price__lte=price).exclude(id=product_id).distinct()[:3]




#Get Fragrance Layers of a product
class ProductFragranceLayerViewSet(generics.ListCreateAPIView):
    serializer_class = FragranceLayerSerializer
    parser_classes=[MultiPartParser, FormParser]

    def get_queryset(self):
        product_id = self.kwargs['pk']
        return ProductFragranceLayer.objects.filter(product_id=product_id)  



class ProductFragranceLayerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProductFragranceLayer.objects.all()
    serializer_class = FragranceLayerSerializer
    parser_classes=[MultiPartParser, FormParser]



class DiscoverLayer_pic_ListView(generics.ListCreateAPIView):
    serializer_class = DiscoverLayer_pic_Serializer

    def get_queryset(self):
        product_id = self.kwargs['pk']
        return Discover_Layer_pictures.objects.filter(product_id=product_id)
    def perform_create(self, serializer):
        product_id = self.kwargs['pk']
        product = Product.objects.get(id=product_id)
        if Discover_Layer_pictures.objects.filter(product=product).exists():
            raise serializers.ValidationError("Only one Discover Layer picture is allowed per product.")
        serializer.save(product=product)

class DiscoverLayer_pic_DetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Discover_Layer_pictures.objects.all()
    serializer_class = DiscoverLayer_pic_Serializer
    parser_classes=[MultiPartParser, FormParser]
    def get_queryset(self):
        product_id = self.kwargs['pk']
        return Discover_Layer_pictures.objects.filter(product_id=product_id)



class Get_Fragrance_family_Data(APIView):

    def get(self, request, pk):

        product = get_object_or_404(Product, id=pk)

        fragrance_families = product.fragrance_families.all()

        count = fragrance_families.count()

        number_words = {
            0: "zero",
            1: "one",
            2: "two",
            3: "three",
            4: "four",
            5: "five",
            6: "six",
            7: "seven",
            8: "eight",
            9: "nine",
            10: "ten"
        }

        count_string = number_words.get(count, str(count))

        serializer = FragranceFamilySerializer(
            fragrance_families,
            many=True
        )

        return Response({
            "product_id": product.id,
            "product_name": product.name,
            "total_family_count": count_string,
            "fragrance_families": serializer.data
        })