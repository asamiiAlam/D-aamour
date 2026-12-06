from django.contrib import admin
from django.urls import include, path
from . views import FooterDetailView, HeroDetailView, HeroViewSet,FooterViewSet
urlpatterns = [
    path('hero_page_data/', HeroViewSet.as_view(), name='hero_page_data'),
    path('footer/', FooterViewSet.as_view(), name='footer'),
    path('hero_page_data/edit/', HeroDetailView.as_view(), name='hero_detail'),
    path('footer/edit/', FooterDetailView.as_view(), name='footer_detail'),
    
    
    ]
