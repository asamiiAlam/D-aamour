
from django.urls import path

from .views import (
    ContactHeroViewSet,
    ContactHeroDetailView,
    ContactMapViewSet,
    ContactMapDetailView,
    LinksViewSet,
    LinksDetailView,
    LetsTalkViewSet,
    LetsTalkDetailView

)


urlpatterns = [

    # CONTACT HERO
    path(
        'hero/',
        ContactHeroViewSet.as_view(),
        name='contact_hero'
    ),

    path(
        'hero/edit/',
        ContactHeroDetailView.as_view(),
        name='contact_hero_edit'
    ),

    # CONTACT INFORMATION
    path(
        'information/',
        ContactMapViewSet.as_view(),
        name='contact_information'
    ),

    path(
        'information/edit/',
        ContactMapDetailView.as_view(),
        name='contact_information_edit'
    ),

    # SOCIAL LINKS
    path(
        'links/',
        LinksViewSet.as_view(),
        name='contact_links'
    ),

    path(
        'links/edit/',
        LinksDetailView.as_view(),
        name='contact_links_edit'
    ),
    path(
        'lets-talk/',
        LetsTalkViewSet.as_view(),
        name='lets_talk'
    ),
    path(
        'lets-talk/<int:pk>/',
        LetsTalkDetailView.as_view(),
        name='lets_talk_detail'
    ),

]
