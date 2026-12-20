from django.shortcuts import render

# Create your views here.

from rest_framework import generics, viewsets
from rest_framework.parsers import MultiPartParser, FormParser

from django.shortcuts import get_object_or_404

from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    ContactHero,
    ContactMap,
    LetsTalk,
    Links
)

from .serializers import (
    ContactHeroSerializer,
    ContactMapSerializer,

    LetsTalkSerializerForHome,
    LetsTalkSerializerforDashboard,
    LinksSerializer
)


# Reusable permission
class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


# CONTACT HERO
class ContactHeroViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = ContactHero.objects.all()
    serializer_class = ContactHeroSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class ContactHeroDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = ContactHero.objects.all()
    serializer_class = ContactHeroSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# CONTACT INFORMATION
class ContactMapViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = ContactMap.objects.all()
    serializer_class = ContactMapSerializer
    pagination_class = None


class ContactMapDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = ContactMap.objects.all()
    serializer_class = ContactMapSerializer

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# SOCIAL LINKS
class LinksViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = Links.objects.all()
    serializer_class = LinksSerializer
    pagination_class = None


class LinksDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = Links.objects.all()
    serializer_class = LinksSerializer

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


#letsTalkSerializer
from rest_framework.permissions import AllowAny
class LetsTalkViewSet(
   
    generics.ListCreateAPIView
):
    queryset = LetsTalk.objects.all()
    serializer_class = LetsTalkSerializerForHome
    permission_classes = [AllowAny]  # Allow anyone to submit the form


class LetsTalkDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView):
    queryset = LetsTalk.objects.all()
    serializer_class = LetsTalkSerializerforDashboard

