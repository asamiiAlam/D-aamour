
from django.http import Http404

from rest_framework import generics

from Daamour.permissions import IsStaffOrReadOnly

from .models import (
    Every_Scent_Begins_With_A_Feeling,
    Find_The_Character_That_Speaks_For_You,
    First_Impression,
    FragrancePageHero,
    Notes
)

from .serializers import (
    Every_Scent_Begins_With_A_FeelingSerializer,
    Find_The_Character_That_Speaks_For_YouSerializer,
    First_ImpressionSerializer,
    FragrancePageHeroSerializer,
    NotesSerializer
)


# ==========================================
# REUSABLE MIXINS
# ==========================================

class StaffOnlyWriteMixin:
    permission_classes = [IsStaffOrReadOnly]


class SingletonObjectMixin:

    def get_object(self):

        queryset = self.filter_queryset(
            self.get_queryset()
        )

        obj = queryset.first()

        if obj is None:
            raise Http404("This section has not been created yet.")

        self.check_object_permissions(
            self.request,
            obj
        )

        return obj


# ==========================================
# FRAGRANCE PAGE HERO
# ==========================================

class FragrancePageHeroViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):

    queryset = FragrancePageHero.objects.all()

    serializer_class = FragrancePageHeroSerializer

    pagination_class = None


class FragrancePageHeroDetailView(
    StaffOnlyWriteMixin,
    SingletonObjectMixin,
    generics.RetrieveUpdateAPIView
):

    queryset = FragrancePageHero.objects.all()

    serializer_class = FragrancePageHeroSerializer


# ==========================================
# FIRST IMPRESSION
# ==========================================

class First_ImpressionViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):

    queryset = First_Impression.objects.all()

    serializer_class = First_ImpressionSerializer

    pagination_class = None


class First_ImpressionDetailView(
    StaffOnlyWriteMixin,
    SingletonObjectMixin,
    generics.RetrieveUpdateAPIView
):

    queryset = First_Impression.objects.all()

    serializer_class = First_ImpressionSerializer


# ==========================================
# NOTES SECTION
# ==========================================

class NotesViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):

    queryset = queryset = Notes.objects.prefetch_related(
    "fragrance_families"
   )

    serializer_class = NotesSerializer

    pagination_class = None


class NotesDetailView(
    StaffOnlyWriteMixin,
    SingletonObjectMixin,
    generics.RetrieveUpdateAPIView
):

    queryset = Notes.objects.prefetch_related(
        'fragrance_families'
    )

    serializer_class = NotesSerializer


# ==========================================
# FIND THE CHARACTERS THAT SPEAK TO YOU
# ==========================================

class Find_The_Characters_That_SPeak_To_You(
    StaffOnlyWriteMixin,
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

    pagination_class = None


class Find_The_Characters_That_Speak_To_You(
    StaffOnlyWriteMixin,
    SingletonObjectMixin,
    generics.RetrieveUpdateAPIView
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






class Every_Scent_Begins_With_A_FeelingViewSet(
    StaffOnlyWriteMixin,
    generics.ListCreateAPIView
):
   
    serializer_class = Every_Scent_Begins_With_A_FeelingSerializer

    queryset = Every_Scent_Begins_With_A_Feeling.objects.all()
    filterset_fields = ["products__mood"]
    pagination_class = None

class Every_Scent_Begins_With_A_FeelingDetailView(
    StaffOnlyWriteMixin,
    SingletonObjectMixin,
    generics.RetrieveUpdateAPIView
):
    
    

    serializer_class = Every_Scent_Begins_With_A_FeelingSerializer

    queryset = Every_Scent_Begins_With_A_Feeling.objects.all()