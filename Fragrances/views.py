from django.shortcuts import render

from .models import Find_The_Character_That_Speaks_For_You, First_Impression, FragrancePageHero, Notes
from .serializers import Find_The_Character_That_Speaks_For_YouSerializer, First_ImpressionSerializer, FragrancePageHeroSerializer, NotesSerializer
from rest_framework import generics
# Create your views here.



class FragrancePageHeroViewSet(generics.ListCreateAPIView):
    queryset = FragrancePageHero.objects.all()
    serializer_class = FragrancePageHeroSerializer




class FragrancePageHeroDetailView(generics.RetrieveUpdateAPIView):
    queryset = FragrancePageHero.objects.all()
    serializer_class = FragrancePageHeroSerializer

    def get_object(self):
        obj = self.queryset.first()
        if not obj:
            obj = FragrancePageHero.objects.create()
        return obj


class First_ImpressionViewSet(generics.ListCreateAPIView):
    queryset = First_Impression.objects.all()
    serializer_class = First_ImpressionSerializer

class First_ImpressionDetailView(generics.RetrieveUpdateAPIView):
    queryset = First_Impression.objects.all()
    serializer_class = First_ImpressionSerializer

    def get_object(self):
        obj = self.queryset.first()
        if not obj:
            obj = First_Impression.objects.create()
        return obj



#Notes Section 


class NotesViewSet(generics.ListCreateAPIView):
    queryset = Notes.objects.all()
    serializer_class = NotesSerializer  


class NotesDetailView(generics.RetrieveUpdateAPIView):
    queryset = Notes.objects.all()
    serializer_class = NotesSerializer

    def get_object(self):
        obj = self.queryset.first()
        if not obj:
            obj = Notes.objects.create()
        return obj



from Perfumes.models import Product

class Find_The_Characters_That_SPeak_To_You(
    generics.ListCreateAPIView
):
    serializer_class = Find_The_Character_That_Speaks_For_YouSerializer
    queryset = Find_The_Character_That_Speaks_For_You.objects.select_related(
        'product_1',
        'product_2',
        'product_3'
    ).prefetch_related(
        'product_1__fragrance_families',
        'product_2__fragrance_families',
        'product_3__fragrance_families'
    )

    

   
class Find_The_Characters_That_Speak_To_You(generics.RetrieveDestroyAPIView):
     serializer_class = Find_The_Character_That_Speaks_For_YouSerializer
     queryset = Find_The_Character_That_Speaks_For_You.objects.select_related(
            'product_1',
            'product_2',
            'product_3'
        ).prefetch_related(
            'product_1__fragrance_families',
            'product_2__fragrance_families',
            'product_3__fragrance_families'
        )
    
   







