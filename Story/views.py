from django.shortcuts import render

# Create your views here.

from rest_framework import generics
from rest_framework.parsers import MultiPartParser, FormParser

from django.shortcuts import get_object_or_404

from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    StoryHero,
    StoryFeeling,
    StoryBoundaries,
    From_An_IDea_To_A_Expression,
    A_World_Shaped_By_Scent
)

from .serializers import (
    StoryHeroSerializer,
    StoryFeelingSerializer,
    StoryBoundariesSerializer,
    StoryExpressionSerializer,
    StoryWorldSerializer
)


# Reusable permission
class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


# STORY HERO
class StoryHeroViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = StoryHero.objects.all()
    serializer_class = StoryHeroSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class StoryHeroDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = StoryHero.objects.all()
    serializer_class = StoryHeroSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# STARTED WITH A FEELING
class StoryFeelingViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = StoryFeeling.objects.all()
    serializer_class = StoryFeelingSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class StoryFeelingDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = StoryFeeling.objects.all()
    serializer_class = StoryFeelingSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# FRAGRANCE WITHOUT BOUNDARIES
class StoryBoundariesViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = StoryBoundaries.objects.all()
    serializer_class = StoryBoundariesSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class StoryBoundariesDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = StoryBoundaries.objects.all()
    serializer_class = StoryBoundariesSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# FROM AN IDEA TO AN EXPRESSION
class StoryExpressionViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = From_An_IDea_To_A_Expression.objects.all()
    serializer_class = StoryExpressionSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class StoryExpressionDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = From_An_IDea_To_A_Expression.objects.all()
    serializer_class = StoryExpressionSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj


# A WORLD SHAPED BY SCENT
class StoryWorldViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
    queryset = A_World_Shaped_By_Scent.objects.all()
    serializer_class = StoryWorldSerializer
    pagination_class = None
    parser_classes = [MultiPartParser, FormParser]


class StoryWorldDetailView(
    StaffOnlyWriteMixin,
    generics.RetrieveUpdateAPIView
):
    queryset = A_World_Shaped_By_Scent.objects.all()
    serializer_class = StoryWorldSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        obj = get_object_or_404(
            self.get_queryset(),
            singleton=True
        )

        self.check_object_permissions(self.request, obj)
        return obj
