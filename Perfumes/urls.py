from django.contrib import admin
from django.urls import include, path
from . views import ProductViewSet, FragranceFamilyViewSet, ProductDetailView
urlpatterns = [
path('fragrance_family/', FragranceFamilyViewSet.as_view(), name='fragrance_family'),
path('product/', ProductViewSet.as_view(), name='product'),
path('product/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),


]
