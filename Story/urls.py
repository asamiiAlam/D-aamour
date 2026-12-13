
from django.urls import path

from .views import (
    StoryHeroViewSet,
    StoryHeroDetailView,
    StoryFeelingViewSet,
    StoryFeelingDetailView,
    StoryBoundariesViewSet,
    StoryBoundariesDetailView,
    StoryExpressionViewSet,
    StoryExpressionDetailView,
    StoryWorldViewSet,
    StoryWorldDetailView
)


urlpatterns = [

    # STORY HERO
    path(
        'hero/',
        StoryHeroViewSet.as_view(),
        name='story_hero'
    ),
    path(
        'hero/edit/',
        StoryHeroDetailView.as_view(),
        name='story_hero_edit'
    ),

    # STARTED WITH A FEELING
    path(
        'feeling/',
        StoryFeelingViewSet.as_view(),
        name='story_feeling'
    ),
    path(
        'feeling/edit/',
        StoryFeelingDetailView.as_view(),
        name='story_feeling_edit'
    ),

    # FRAGRANCE WITHOUT BOUNDARIES
    path(
        'boundaries/',
        StoryBoundariesViewSet.as_view(),
        name='story_boundaries'
    ),
    path(
        'boundaries/edit/',
        StoryBoundariesDetailView.as_view(),
        name='story_boundaries_edit'
    ),

    # FROM AN IDEA TO AN EXPRESSION
    path(
        'expression/',
        StoryExpressionViewSet.as_view(),
        name='story_expression'
    ),
    path(
        'expression/edit/',
        StoryExpressionDetailView.as_view(),
        name='story_expression_edit'
    ),

    # A WORLD SHAPED BY SCENT
    path(
        'world/',
        StoryWorldViewSet.as_view(),
        name='story_world'
    ),
    path(
        'world/edit/',
        StoryWorldDetailView.as_view(),
        name='story_world_edit'
    ),

]
