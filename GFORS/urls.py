from rest_framework.routers import DefaultRouter, path

from .views import (
    BrandGlobalStandardsViewSet,
    ContactPageViewSet,
    GetAllVariantsOfAProductView,
    ProductDetailedBenefitsByProductView,
    ProductFeaturesViewSet,
    StoreViewSet,
    CategoryViewSet,
    IngredientsViewSet,
    ProductViewSet,
    GetProductsForHomeViewSet,
    ProductVariantViewSet,
    ProductPictureViewSet,
    OurBestSellersViewSet,
    GFORSFooterViewSet,
    RoundTableViewSet,
    HeroViewSet,
    SeeIngrediensViewSet,
    SkinCareRoutineViewSet,
    DisplayIngredientsViewSet,
    OurStoryHomeViewSet,
    ProductCollectionPageViewSet,
    FAQPictureViewSet,
    ShapingTheFutureViewSet,
    SustainabilityViewSet,
    SystemOfCareViewSet,
    CertificationViewSet,
    ProductDetailedBenefitsViewSet,
    GalleryViewSet,
    GalleryImageViewSet,
    BrandStoryHeroViewSet,
    BrandPhilosophyViewSet,
    BrandTechnologyViewSet,
    ContactSubmissionViewSet,
    GetAllVariantsOfAProductView,
    GetAllProductPicturesOfAProductView,
    ContactFormSubmissionViewSet,
    MissionVisionViewSet,
    ALlFeaturesOfAProductView,
    AllCertificationsOfAProductViewSet,
    ContactFormAdminViewSet,
    ContactFAQViewSet,

  
)

router = DefaultRouter()

router.register("stores", StoreViewSet, basename="stores")
router.register("categories", CategoryViewSet, basename="categories")
router.register("mission-vision", MissionVisionViewSet, basename="mission-vision")
router.register("ingredients", IngredientsViewSet, basename="ingredients")
router.register("products", ProductViewSet, basename="products")
router.register("home-products", GetProductsForHomeViewSet, basename="home-products")
router.register("product-variants", ProductVariantViewSet, basename="product-variants")
router.register("product-pictures", ProductPictureViewSet, basename="product-pictures")
router.register("best-sellers", OurBestSellersViewSet, basename="best-sellers")
router.register("footer", GFORSFooterViewSet, basename="footer")
router.register("round-tables", RoundTableViewSet, basename="round-tables")
router.register("hero", HeroViewSet, basename="hero")
router.register("see-ingredients", SeeIngrediensViewSet, basename="see-ingredients")
router.register(
    "skin-care-routine", SkinCareRoutineViewSet, basename="skin-care-routine"
)
router.register(
    "contact-page",
    ContactPageViewSet,
    basename="contact-page"
)
router.register(
    "contact-faqs", ContactFAQViewSet, basename="contact-faqs")
router.register(
    "display-ingredients", DisplayIngredientsViewSet, basename="display-ingredients"
)
router.register("contact-form-admin", ContactFormAdminViewSet, basename="contact-form-admin")
router.register(
    "product-features",
    ProductFeaturesViewSet,
    basename="product-features"
)

router.register("our-story-home", OurStoryHomeViewSet, basename="our-story-home")
router.register(
    "product-collection-page",
    ProductCollectionPageViewSet,
    basename="product-collection-page",
)
router.register("faq-pictures", FAQPictureViewSet, basename="faq-pictures")
router.register(
    "shaping-the-future", ShapingTheFutureViewSet, basename="shaping-the-future"
)
router.register("system-of-care", SystemOfCareViewSet, basename="system-of-care")
router.register("certifications", CertificationViewSet, basename="certifications")
router.register(
    "product-details-benefits",
    ProductDetailedBenefitsViewSet,
    basename="product-details-benefits",
)

router.register("gallery", GalleryViewSet, basename="gallery")
router.register("gallery-images", GalleryImageViewSet, basename="gallery-images")

router.register("brand-story/hero", BrandStoryHeroViewSet, basename="brand-story-hero")
router.register(
    "brand-story/philosophy", BrandPhilosophyViewSet, basename="brand-story-philosophy"
)
router.register(
    "brand-story/technology", BrandTechnologyViewSet, basename="brand-story-technology"
)
router.register("sustainability", SustainabilityViewSet, basename="sustainability")
router.register(
    "contact-submission", ContactSubmissionViewSet, basename="contact-submissions"
)
router.register(
    "brand-story/global-standards",
    BrandGlobalStandardsViewSet,
    basename="brand-global-standards",
)
urlpatterns = [
    path(
        "products/<int:product_id>/variants/",
        GetAllVariantsOfAProductView.as_view(),
        name="product-variants-by-product",
    ),
    path(
        "products/<int:product_id>/pictures/",
        GetAllProductPicturesOfAProductView.as_view(),
        name="product-pictures-by-product",
    ),
    path(
        "contact-form-submission/",
        ContactFormSubmissionViewSet.as_view(),
        name="contact-form-submissions",
    ),
 
    path(
     'All-features-of-a-product/<int:product_id>/',
     ALlFeaturesOfAProductView.as_view(),
    ),
    path(
     'All-certifications-of-a-product/<int:product_id>/',
     AllCertificationsOfAProductViewSet.as_view(),
    ),
    path(
    "product-detailed-benefits/<int:product_id>/",
    ProductDetailedBenefitsByProductView.as_view(),
    name="product-detailed-benefits-by-product"
)
   
   
] + router.urls
