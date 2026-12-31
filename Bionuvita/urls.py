
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    BinouvitaCategoryViewSet,
    BinouvitaConcernViewSet,
    BinouvitaIngredientViewSet,
    BinouvitaCertificationViewSet,
    BinouvitaProductImagesViewSet,
    BinouvitaProductViewSet,
    BinouvitaProductsForHomeView,
    ProductHighlightViewSet,
    WaysToEnjoyViewSet,
    BottleDetailsViewSet,
    FAQViewset,
    TrustedBySectionForBionuvitaViewSet,
    RepresentativeOfProductViewSet,
    HeroViewset,
    BionuvitaFooterViewset,
    BionuvitaContactInfoVIewset,
    FindUsOnContactInfoViewSet,
    WellnessNeedsViewSet,
    OurProductsViewSet,
    OurStoryViewSet,
    OurProcessSerializerViewSet,
    QualityPromiseDetailsViewSet,
    BinouvitaContactFormSubmissionViewSet,
    ShopsViewset,
    BinouvitaContactFormEditSubmissionViewSet,
    BannersForHomeViewSet
)


router = DefaultRouter()


# ============================================================
# PRODUCT CATALOGUE
# ============================================================

router.register(
    r"categories",
    BinouvitaCategoryViewSet,
    basename="bionuvita-category"
)

router.register(
    r"concerns",
    BinouvitaConcernViewSet,
    basename="bionuvita-concern"
)

router.register(
    r"ingredients",
    BinouvitaIngredientViewSet,
    basename="bionuvita-ingredient"
)

router.register(
    r"certifications",
    BinouvitaCertificationViewSet,
    basename="bionuvita-certification"
)


# ============================================================
# PRODUCTS
# ============================================================

router.register(
    r"products",
    BinouvitaProductViewSet,
    basename="bionuvita-product"
)

router.register(
    r"product-images",
    BinouvitaProductImagesViewSet,
    basename="bionuvita-product-image"
)

router.register(
    r"product-highlights",
    ProductHighlightViewSet,
    basename="bionuvita-product-highlight"
)

router.register(
    r"ways-to-enjoy",
    WaysToEnjoyViewSet,
    basename="bionuvita-ways-to-enjoy"
)

router.register(
    r"bottle-details",
    BottleDetailsViewSet,
    basename="bionuvita-bottle-detail"
)

router.register(
    r"faqs",
    FAQViewset,
    basename="bionuvita-faq"
)

router.register(
    r"trusted-by",
    TrustedBySectionForBionuvitaViewSet,
    basename="bionuvita-trusted-by"
)

router.register(
    r"representatives",
    RepresentativeOfProductViewSet,
    basename="bionuvita-representative"
)


# ============================================================
# HOMEPAGE SECTIONS
# ============================================================

router.register(
    r"hero",
    HeroViewset,
    basename="bionuvita-hero"
)

router.register(
    r"our-products",
    OurProductsViewSet,
    basename="bionuvita-our-products"
)

router.register(
    r"our-story",
    OurStoryViewSet,
    basename="bionuvita-our-story"
)

router.register(
    r"our-process",
    OurProcessSerializerViewSet,
    basename="bionuvita-our-process"
)

router.register(
    r"wellness-needs",
    WellnessNeedsViewSet,
    basename="bionuvita-wellness-needs"
)

router.register(
    r"quality-promise",
    QualityPromiseDetailsViewSet,
    basename="bionuvita-quality-promise"
)

router.register(
    r"find-us-on",
    FindUsOnContactInfoViewSet,
    basename="bionuvita-find-us-on"
)


# ============================================================
# FOOTER AND CONTACT INFORMATION
# ============================================================

router.register(
    r"footer",
    BionuvitaFooterViewset,
    basename="bionuvita-footer"
)

router.register(
    r"contact-info",
    BionuvitaContactInfoVIewset,
    basename="bionuvita-contact-info"
)


# ============================================================
# CONTACT FORM AND SHOPS
# ============================================================



router.register(
    r"shops",
    ShopsViewset,
    basename="bionuvita-shops"
)
router.register(
    r"banners-for-home",
    BannersForHomeViewSet,
    basename="bionuvita-banners-for-home"
)


urlpatterns = [
    path("", include(router.urls)),
     path(
        "home/products/",
        BinouvitaProductsForHomeView.as_view(),
        name="binouvita-home-products"
    ),
    path(
    "contact-submissions/",
    BinouvitaContactFormSubmissionViewSet.as_view(),
    name="bionuvita-contact-submission"
    
),
path(
    "contact-submissions/edit/",
    BinouvitaContactFormEditSubmissionViewSet.as_view({'get': 'list', 'put': 'update', 'patch': 'partial_update'}),
    name="bionuvita-contact-submission-edit"
)
]
