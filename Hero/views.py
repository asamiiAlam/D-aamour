from django.shortcuts import render
from rest_framework import generics, generics, viewsets

from .models import Hero,Footer
from .serializers import HeroSerializer,FooterSerializer

# Create your views here.
class HeroViewSet(generics.ListCreateAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer


class FooterViewSet(generics.ListCreateAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer

class HeroDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer
    def get_object(self):
        return self.queryset.first() 

class FooterDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Footer.objects.all()
    serializer_class = FooterSerializer
    def get_object(self):
        return self.queryset.first()

