from django.contrib import admin
from django.urls import include, path


from .views import First_ImpressionDetailView,Find_The_Characters_That_SPeak_To_You, Find_The_Characters_That_Speak_To_You,FragrancePageHeroViewSet,First_ImpressionViewSet, FragrancePageHeroDetailView, NotesDetailView, NotesViewSet

urlpatterns = [
    path('fragrance_page_hero/', FragrancePageHeroViewSet.as_view(), name='fragrance_page_hero'),
    path('fragrance_page_hero/edit/', FragrancePageHeroDetailView.as_view(),name='fragrance_page_hero_detail'),

    path('first_impression/', First_ImpressionViewSet.as_view(), name='first_impression'),
    path('first_impression/edit/', First_ImpressionDetailView.as_view(), name='first_impression_detail'),

    path('notes/', NotesViewSet.as_view(), name='notes'),
    path('notes/edit/', NotesDetailView.as_view(), name='notes_detail'),


    path('find_the_characters_that_speak_to_you/', Find_The_Characters_That_SPeak_To_You.as_view(), name='find_the_characters_that_speak_to_you'),
    path('find_the_characters_that_speak_to_you/<int:pk>/', Find_The_Characters_That_Speak_To_You.as_view(), name='find_the_characters_that_speak_to_you_detail'),


]

