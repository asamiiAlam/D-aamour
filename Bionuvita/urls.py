
from rest_framework.routers import DefaultRouter

from .views import (
    BinouvitaCategoryViewSet,
    BinouvitaConcernViewSet,
    BinouvitaIngredientViewSet,
    BinouvitaProductViewSet,
    BinouvitaProductImagesViewSet,
    BionuvitaProductsForHomeViewSet
)

router = DefaultRouter()

router.register(
    r"categories",
    BinouvitaCategoryViewSet,
    basename="binouvita-category"
)

router.register(
    r"concerns",
    BinouvitaConcernViewSet,
    basename="binouvita-concern"
)

router.register(
    r"ingredients",
    BinouvitaIngredientViewSet,
    basename="binouvita-ingredient"
)

router.register(
    r"bionuvita-products",
    BinouvitaProductViewSet,
    basename="binouvita-product"
)

router.register(
    r"bionuvita-product-images",
    BinouvitaProductImagesViewSet,
    basename="binouvita-product-image"
)
router.register(
    r"bionuvita-products-for-home",
    BionuvitaProductsForHomeViewSet,
    basename="bionuvita-products-for-home"
)

urlpatterns = router.urls
