

# Create your views here.
from . models import Discover_Layer_pictures, FragranceFamily,Product,  Product_Impression_Section,Product_Pictures, ProductFragranceLayer
from .serializers import DiscoverLayer_pic_Serializer, FragranceFamilySerializer,  FragranceLayerSerializer, Product_Impression_Section_Serializer, ProductPictureSerializer,ProductSerializer, ProductSerializer_forhome
from rest_framework import generics, serializers
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
class FragranceFamilyViewSet(generics.ListCreateAPIView):
    queryset = FragranceFamily.objects.all()
    serializer_class = FragranceFamilySerializer


class FragranceFamilyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FragranceFamily.objects.all()
    serializer_class = FragranceFamilySerializer



class ProductViewSet(generics.ListCreateAPIView):
    queryset = Product.objects.prefetch_related('fragrance_families', 'pictures').order_by('id')
    serializer_class = ProductSerializer
    parser_classes=[MultiPartParser, FormParser]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.prefetch_related('fragrance_families', 'pictures').all()
    serializer_class = ProductSerializer



class ProductPictureViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product_Pictures.objects.all()
    serializer_class = ProductPictureSerializer
    parser_classes=[MultiPartParser, FormParser]
    def perform_destroy(self, instance):

        picture_count = Product_Pictures.objects.filter(
            product_id=instance.product_id
        ).count()

        if picture_count <= 1:
            raise serializers.ValidationError({
                "image": "A product must have at least one picture."
            })

        instance.delete()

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
        product = get_object_or_404(Product, id=product_id)
        fragrance_families = product.fragrance_families.all()
        price=product.price
        return Product.objects.filter(fragrance_families__in=fragrance_families, price__lte=price).exclude(id=product_id).prefetch_related('fragrance_families', 'pictures').distinct()[:3]




#Get Fragrance Layers of a product
class ProductFragranceLayerViewSet(generics.ListCreateAPIView):
    serializer_class = FragranceLayerSerializer
    parser_classes=[MultiPartParser, FormParser]

    def get_queryset(self):
        product_id = self.kwargs['pk']
        return ProductFragranceLayer.objects.filter(product_id=product_id)  

    def perform_create(self, serializer):
        product_id = self.kwargs['pk']
        product = get_object_or_404(Product, pk=product_id)
        serializer.save(product=product)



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
        product = get_object_or_404(Product, pk=product_id)
        if Discover_Layer_pictures.objects.filter(product=product).exists():
            raise serializers.ValidationError("Only one Discover Layer picture is allowed per product.")
        serializer.save(product=product)

class DiscoverLayer_pic_DetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Discover_Layer_pictures.objects.all()
    serializer_class = DiscoverLayer_pic_Serializer
    parser_classes=[MultiPartParser, FormParser]
    lookup_field = 'product_id'
    lookup_url_kwarg = 'pk'



class Get_Fragrance_family_Data(APIView):

    def get(self, request, pk):

        product = get_object_or_404(Product, id=pk)

        fragrance_families = product.fragrance_families.all()

       

        serializer = FragranceFamilySerializer(
            fragrance_families,
            many=True
        )

        return Response({
            "product_id": product.id,
            "product_name": product.name,
            "fragrance_families": serializer.data
        })


#Get_products_for_home
class Get_Products_for_home(generics.ListAPIView):

    serializer_class = ProductSerializer_forhome

    queryset = Product.objects.prefetch_related(
        'pictures',
        'fragrance_families'
    ).order_by('id')




#product_impression_picture
class ProductImpression_SectionView(generics.ListCreateAPIView):
    queryset = Product_Impression_Section.objects.all()
    serializer_class = Product_Impression_Section_Serializer
    parser_classes=[MultiPartParser, FormParser]
class ProductImpression_SectionViewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product_Impression_Section.objects.all()
    serializer_class = Product_Impression_Section_Serializer
    parser_classes=[MultiPartParser, FormParser]



