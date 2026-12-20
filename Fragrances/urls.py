from django.contrib import admin
from django.urls import include, path


from .views import Every_Scent_Begins_With_A_FeelingDetailView, Every_Scent_Begins_With_A_FeelingViewSet, First_ImpressionDetailView,Find_The_Characters_That_SPeak_To_You, Find_The_Characters_That_Speak_To_You,FragrancePageHeroViewSet,First_ImpressionViewSet, FragrancePageHeroDetailView, NotesDetailView, NotesViewSet

urlpatterns = [
    path('fragrance-page-hero/', FragrancePageHeroViewSet.as_view(), name='fragrance_page_hero'),
    path('fragrance-page-hero/edit/', FragrancePageHeroDetailView.as_view(),name='fragrance_page_hero_detail'),

    path('first-impression/', First_ImpressionViewSet.as_view(), name='first_impression'),
    path('first-impression/edit/', First_ImpressionDetailView.as_view(), name='first_impression_detail'),

    path('notes/', NotesViewSet.as_view(), name='notes'),
    path('notes/edit/', NotesDetailView.as_view(), name='notes_detail'),



    path('find-the-characters-that-speak-to-you/', Find_The_Characters_That_SPeak_To_You.as_view(), name='find_the_characters_that_speak_to_you'),
    path('find-the-characters-that-speak-to-you/<int:pk>/', Find_The_Characters_That_Speak_To_You.as_view(), name='find_the_characters_that_speak_to_you_detail'),


  #every scent begins with a feeling
    path('every-scent-begins-with-a-feeling/', Every_Scent_Begins_With_A_FeelingViewSet.as_view(), name='every_scent_begins_with_a_feeling'),
    path('every-scent-begins-with-a-feeling/edit/', Every_Scent_Begins_With_A_FeelingDetailView.as_view(), name='every_scent_begins_with_a_feeling_detail'),

]

