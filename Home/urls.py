from django.contrib import admin
from django.urls import include, path
from . views import DiscoverMoreSectionDetailView, DiscoverMoreSectionViewSet,FooterDetailView,BrandStorySectionViewSet,Our_Best_SellerViewSet,Our_Best_SellerDetailView,BrandStorySectionDetailView, OurRecommendationsViewSet,OurRecommendationsDetailView,HeroDetailView, HeroViewSet,FooterViewSet
urlpatterns = [
    path('hero_page_data/', HeroViewSet.as_view(), name='hero_page_data'),
    path('footer/', FooterViewSet.as_view(), name='footer'),
    path('hero_page_data/edit/', HeroDetailView.as_view(), name='hero_detail'),
    path('footer/edit/', FooterDetailView.as_view(), name='footer_detail'),
    path('our_recommendations/', OurRecommendationsViewSet.as_view(), name='our_recommendations'),
    path('our_recommendations/edit/', OurRecommendationsDetailView.as_view(), name='our_recommendations_detail'),


    #brand story section
    path('brand_story_section/', BrandStorySectionViewSet.as_view(), name='brand_story_section'),
    path('brand_story_section/edit/', BrandStorySectionDetailView.as_view(), name='brand_story_section_detail'),
    
    #our best sellers
    path('our_best_sellers/', Our_Best_SellerViewSet.as_view(), name='our_best_sellers'),
    path('our_best_sellers/edit/', Our_Best_SellerDetailView.as_view(), name='our_best_sellers_detail'),

    #discover more section
    path('discover_more_section/', DiscoverMoreSectionViewSet.as_view(), name='discover_more_section'),
    path('discover_more_section/edit/', DiscoverMoreSectionDetailView.as_view(), name='discover_more_section_detail'), 

]


