from django.contrib import admin
from django.urls import include, path
from . views import Ingredientviews,IngredientDetailView,Find_Similar_Products,Get_Products_for_home,ProductImpression_SectionView,ProductImpression_SectionViewDetail,FragranceFamilyDetailView,DiscoverLayer_pic_ListView,DiscoverLayer_pic_DetailView ,ProductFragranceLayerDetailView, ProductPicturesListView, ProductViewSet,ProductFragranceLayerViewSet, FragranceFamilyViewSet, Get_Fragrance_family_Data,ProductDetailView,ProductPictureViewSet
urlpatterns = [
path('fragrance_family/', FragranceFamilyViewSet.as_view(), name='fragrance_family'),
path('fragrance_family/<int:pk>/', FragranceFamilyDetailView.as_view(), name='fragrance_family_detail'),
path('product/', ProductViewSet.as_view(), name='product'),
path('product/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
path('product_pictures/<int:pk>/',  ProductPictureViewSet.as_view(), name='product_pictures'),
path('Find_Similar_Products/<int:pk>/', Find_Similar_Products.as_view(), name='find_similar_products'),
path('All_Pics_Of_Product/<int:pk>/', ProductPicturesListView.as_view(), name='product_picture_detail'),
path('product_fragrance_layers/<int:pk>/', ProductFragranceLayerViewSet.as_view(), name='product_fragrance_layers'),
path('fragrance_layer_detail/<int:pk>/', ProductFragranceLayerDetailView.as_view(), name='fragrance_layer_detail'),
path('discover_layer_pic/<int:pk>/', DiscoverLayer_pic_ListView.as_view(), name='discover_layer_pics'),
path('discover_layer_pic_detail/<int:pk>/', DiscoverLayer_pic_DetailView.as_view(), name='discover_layer_pic_detail'),
path('get_fragrance_family_data/<int:pk>/', Get_Fragrance_family_Data.as_view(), name='get_fragrance_family_data'),
path('get_products_for_home/', Get_Products_for_home.as_view(), name='get_products_for_home'),


path('product_impression_section/', ProductImpression_SectionView.as_view(), name='product_impression_section'),
path('product_impression_section_detail/<int:pk>/', ProductImpression_SectionViewDetail.as_view(), name='product_impression_section_detail'),


#Ingredient urls
path('ingredient/', Ingredientviews.as_view(), name='ingredient'),
path('ingredient/<int:pk>/', IngredientDetailView.as_view(), name='ingredient_detail'),


]
