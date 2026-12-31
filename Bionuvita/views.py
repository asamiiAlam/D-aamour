from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.permissions import AllowAny
from rest_framework import viewsets
from Daamour.permissions import IsStaffOrReadOnly
from django.db.models import Prefetch
from Bionuvita.models import (
    
    
    FAQ,
    BinouvitaCategory,
    BinouvitaCertification,
    BinouvitaConcern,
    BinouvitaContactFormSubmission,
    BinouvitaIngredient,
    BinouvitaProduct,
    BinouvitaProductImages,
    BionuvitaContactInfo,
    BionuvitaFooter,
    BottleDetails,
    FindUsOn,
    Hero,
    OurProcess,
    OurProducts,
    OurStory,
    ProductHighlight,
    QualityPromiseDetails,
    RepresentativeOfProduct,
    Shops,
    WaysToEnjoy,
    TrustedBySectionForProduct,
    WellnessNeeds,
    BannersForHome


)


from . serializers import (
BinouvitaContactFormEditSerializer,
BinouvitaProductsForHomeSerializer,
 BinouvitaCategorySerializer,
 BinouvitaConcernSerializer,
 BinouvitaContactFormSubmissionSerializer,
 BinouvitaIngredientSerializer,
 BinouvitaCertificationSerializer,
 BinouvitaProductImagesSerializer,
 BinouvitaProductSerializer,
 BionuvitaContactInfoSerializer,
 BottleDetailsSerializer,
CategoryWithProductsSerializer,
 FAQSerializer,
 FindUsOnSerializer,
 HeroSerializer,
 OurProcessSerializer,
 OurProductsSerializer,
 OurStorySerializer,
 ProductHighlightSerializer,
 QualityPromiseDetailsSerializer,
 RepresentativeOfProductSerializer,
 ShopsSerializer,
 TrustedBySectionForProductSerializer,
 WaysToEnjoySerializer,
 BionuvitaFooterSerializer,
 WellnessNeedsSerializer,
 BannerForHomeSerializer

)

class BinouvitaCategoryViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaCategory.objects.all()
    serializer_class = BinouvitaCategorySerializer  
    permission_classes = [IsStaffOrReadOnly]


class BinouvitaConcernViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaConcern.objects.all()
    serializer_class = BinouvitaConcernSerializer
    permission_classes = [IsStaffOrReadOnly]


class BinouvitaIngredientViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaIngredient.objects.all()
    serializer_class = BinouvitaIngredientSerializer
    permission_classes = [IsStaffOrReadOnly]



class BinouvitaCertificationViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaCertification.objects.all()
    serializer_class = BinouvitaCertificationSerializer
    permission_classes = [IsStaffOrReadOnly]



class BinouvitaProductImagesViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaProductImages.objects.all()
    serializer_class = BinouvitaProductImagesSerializer
    permission_classes = [IsStaffOrReadOnly]


class ProductHighlightViewSet(viewsets.ModelViewSet):
    queryset = ProductHighlight.objects.all()
    serializer_class = ProductHighlightSerializer
    permission_classes = [IsStaffOrReadOnly]

class WaysToEnjoyViewSet(viewsets.ModelViewSet):
    queryset = WaysToEnjoy.objects.all()
    serializer_class = WaysToEnjoySerializer
    permission_classes = [IsStaffOrReadOnly]



class BottleDetailsViewSet(viewsets.ModelViewSet):
    queryset = BottleDetails.objects.all()
    serializer_class = BottleDetailsSerializer
    permission_classes = [IsStaffOrReadOnly]


class FAQViewset(viewsets.ModelViewSet): 
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer
    permission_classes = [IsStaffOrReadOnly]


class TrustedBySectionForBionuvitaViewSet(viewsets.ModelViewSet):
    queryset = TrustedBySectionForProduct.objects.all()
    serializer_class = TrustedBySectionForProductSerializer
    permission_classes = [IsStaffOrReadOnly]


class RepresentativeOfProductViewSet(viewsets.ModelViewSet):
    queryset = RepresentativeOfProduct.objects.all()
    serializer_class = RepresentativeOfProductSerializer
    permission_classes = [IsStaffOrReadOnly]






class BinouvitaProductViewSet(viewsets.ModelViewSet):
    queryset = (
        BinouvitaProduct.objects
        .select_related(
            "category",
            "ways_to_enjoy",
            "representatives",
        )
        .prefetch_related(
            "certificates",
            "concerns",
            "ingredients",
            "images",
            "highlights",
            "bottle_details",
            "faqs",
            "trusted_by_section",
        )
    )

    serializer_class = BinouvitaProductSerializer
    permission_classes = [IsStaffOrReadOnly]


#import prefetch

class HeroViewset(viewsets.ModelViewSet):
    queryset = Hero.objects.select_related(
    "product_1__category",
    "product_2__category",
    "product_3__category",
    "product_1",
    "product_2",
    "product_3",
   ).prefetch_related(
    "product_1__concerns",
    "product_2__concerns",
    "product_3__concerns",

    Prefetch(
        "product_1__images",
        queryset=BinouvitaProductImages.objects.order_by("id")[:1],
        to_attr="first_images"
    ),
    Prefetch(
        "product_2__images",
        queryset=BinouvitaProductImages.objects.order_by("id")[:1],
        to_attr="first_images"
    ),
    Prefetch(
        "product_3__images",
        queryset=BinouvitaProductImages.objects.order_by("id")[:1],
        to_attr="first_images"
    )
    )
    serializer_class = HeroSerializer
    permission_classes = [IsStaffOrReadOnly]


class BionuvitaFooterViewset(viewsets.ModelViewSet):
    queryset = BionuvitaFooter.objects.all()
    serializer_class =BionuvitaFooterSerializer

    permission_classes = [IsStaffOrReadOnly]


class BionuvitaContactInfoVIewset(viewsets.ModelViewSet):
    queryset =BionuvitaContactInfo.objects.all()
    serializer_class = BionuvitaContactInfoSerializer
    permission_classes = [IsStaffOrReadOnly]



class FindUsOnContactInfoViewSet(viewsets.ModelViewSet):
    queryset = FindUsOn.objects.all()
    serializer_class = FindUsOnSerializer
    permission_classes = [IsStaffOrReadOnly]


class WellnessNeedsViewSet(viewsets.ModelViewSet):
    queryset = WellnessNeeds.objects.all()
    serializer_class = WellnessNeedsSerializer
    permission_classes = [IsStaffOrReadOnly]



class OurProductsViewSet(viewsets.ModelViewSet):
    queryset = OurProducts.objects.select_related(
        "product_1__category",
        "product_2__category",
        "product_3__category",
        "product_1",
        "product_2",
        "product_3",
       ).prefetch_related(
        "product_1__concerns",
        "product_2__concerns",
        "product_3__concerns",
    
        Prefetch(
            "product_1__images",
            queryset=BinouvitaProductImages.objects.order_by("id")[:1],
            to_attr="first_images"
        ),
        Prefetch(
            "product_2__images",
            queryset=BinouvitaProductImages.objects.order_by("id")[:1],
            to_attr="first_images"
        ),
        Prefetch(
            "product_3__images",
            queryset=BinouvitaProductImages.objects.order_by("id")[:1],
            to_attr="first_images"
        )
        )
    

    serializer_class = OurProductsSerializer
    permission_classes = [IsStaffOrReadOnly]


class OurStoryViewSet(viewsets.ModelViewSet):
    queryset = OurStory.objects.all()
    serializer_class = OurStorySerializer
    permission_classes = [IsStaffOrReadOnly]


class  OurProcessSerializerViewSet(viewsets.ModelViewSet):
    queryset = OurProcess.objects.all()
    serializer_class = OurProcessSerializer
    permission_classes = [IsStaffOrReadOnly]

class QualityPromiseDetailsViewSet(viewsets.ModelViewSet):
    queryset = QualityPromiseDetails.objects.all()
    serializer_class = QualityPromiseDetailsSerializer
    permission_classes = [IsStaffOrReadOnly]

class BinouvitaContactFormSubmissionViewSet(generics.CreateAPIView):
    queryset = BinouvitaContactFormSubmission.objects.all()
    serializer_class = BinouvitaContactFormSubmissionSerializer
    permission_classes = [AllowAny]  # Allow anyone to submit the contact form

class BinouvitaContactFormEditSubmissionViewSet(viewsets.ModelViewSet):
    queryset = BinouvitaContactFormSubmission.objects.all()
    serializer_class = BinouvitaContactFormEditSerializer
    permission_classes = [IsAdminUser]  # Only allow admin users to view/edit submissions
class ShopsViewset(viewsets.ModelViewSet):
    queryset = Shops.objects.all()
    serializer_class = ShopsSerializer
    permission_classes = [IsStaffOrReadOnly]

class BannersForHomeViewSet(viewsets.ModelViewSet):
    queryset = BannersForHome.objects.all()
    serializer_class = BannerForHomeSerializer
    permission_classes = [IsStaffOrReadOnly]

# ============================================================
# PRODUCTS FOR HOME VIEW
# ============================================================
from django.db.models import Prefetch
class BinouvitaProductsForHomeView(generics.ListAPIView):

    serializer_class = BinouvitaProductsForHomeSerializer

    permission_classes = [AllowAny]

    pagination_class = None

    queryset = (
    BinouvitaProduct.objects
    .filter(is_active=True)
    .select_related("category")
    .only(
        "id",
        "name",
        "price",
        "category_id",
        "category__id",
        "category__name",
    )
    .prefetch_related(
        Prefetch(
            "concerns",
            queryset=BinouvitaConcern.objects.only("id", "name")
        ),
        Prefetch(
            "images",
            queryset=BinouvitaProductImages.objects
            .only("id", "product_id", "image")
            .order_by("id")[:1],
            to_attr="first_images"
        )
    )
    .order_by("-id")
    )

class CategoryWithProducts(generics.ListAPIView):
    serializer_class = CategoryWithProductsSerializer
    permission_classes = [AllowAny]
    pagination_class = None

  
    def get_queryset(self):
        return BinouvitaCategory.objects.only(
            "id",
            "name",
            "description"
        ).prefetch_related(
            Prefetch(
                "products",
                queryset=BinouvitaProduct.objects.filter(
                    is_active=True
                ).only(
                    "id",
                    "name",
                    "category_id"
                ).order_by("-created_at", "-id")[:3],
                to_attr="active_products"
            )
        )