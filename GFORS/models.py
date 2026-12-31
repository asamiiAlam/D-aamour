from django.db import models
from Home.models import SingletonModel
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.validators import MinValueValidator
from decimal import Decimal
# ============================================================
# Products
# ============================================================
class Store(models.Model):
    type=(
        ('online','Online'),
        ('offline','Offline'),
        ('both','Both')
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    logo = models.ImageField(upload_to="gfors/stores/logos/", blank=True, null=True)
    store_type = models.CharField(max_length=10, choices=type, default='online')
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Store"
        verbose_name_plural = "Stores"

class Category(models.Model):
    name = models.CharField(max_length=255,unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

class Ingredients(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    icon_pic = models.ImageField(upload_to="gfors/ingredients/icons/", blank=True, null=True)
    Skin_Role = models.TextField(blank=True, null=True)      
    catchphrase = models.TextField(blank=True, null=True)
    display_pic_for_homepage= models.ImageField(upload_to="gfors/ingredients/display_pics/", blank=True, null=True)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ingredient"
        verbose_name_plural = "Ingredients"
# ============================================================
# PRODUCT
# ============================================================

# ============================================================
# PRODUCT VARIANT
# ============================================================


class Product(models.Model):

    name = models.CharField(max_length=255)

    description = models.TextField()

    catchphrase = models.JSONField(default=list)

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    ingredients = models.ManyToManyField(
        Ingredients,
        related_name="products"
    )

    shops = models.ManyToManyField(
        Store,
        related_name="products",
        blank=True
    )

    benefits = models.JSONField(default=list)

    how_to_use = models.TextField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ["-id"]

class ProductVariant(models.Model):
    class SizeUnit(models.TextChoices):
        ML = "ml", "Milliliter"
        L = "l", "Liter"
        G = "g", "Gram"
        KG = "kg", "Kilogram"
        OZ = "oz", "Ounce"
        PCS = "pcs", "Pieces"

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    size = models.CharField(max_length=100)
    size_unit = models.CharField(choices=SizeUnit.choices,max_length=50)

    price = models.DecimalField(    
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    stock = models.PositiveIntegerField(default=0)
    
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product.name} - {self.size}"

    class Meta:
        verbose_name = "Product Variant"
        verbose_name_plural = "Product Variants"

        ordering = ["price"]

        constraints = [
            models.UniqueConstraint(
                fields=["product", "size","size_unit"],
                name="gfors_unique_product_size"
            )
        ]
class ProductPicture(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="pictures"
    )

    image = models.ImageField(
        upload_to="gfors/products/images/"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - Image {self.pk}"

    class Meta:
        verbose_name = "Product Picture"
        verbose_name_plural = "Product Pictures"
        ordering = ["id"]
class Certification(models.Model):
    certification_name= models.CharField(max_length=255)
    certification_description= models.TextField()
    certification_pic= models.ImageField(upload_to="gfors/products/certifications/")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.certification_name

# ============================================================
# GFORS FOOTER
# ============================================================

class GFORSFooter(SingletonModel):

    logo = models.ImageField(upload_to="gfors/footer/")
    footer_image = models.ImageField(upload_to="gfors/footer/")

    social_media_1_link= models.URLField(blank=True, null=True)
    social_media_2_link= models.URLField(blank=True, null=True)
    social_media_1_pic= models.ImageField(upload_to="gfors/footer/social_media/")
    social_media_2_pic= models.ImageField(upload_to="gfors/footer/social_media/")

    company_name = models.CharField(max_length=255)
    business_registration_number = models.CharField(max_length=100)
    email = models.EmailField()
    company_address = models.TextField()

    customer_service_title = models.CharField(max_length=255)
    customer_service_description = models.TextField()

    phone_number_1 = models.CharField(max_length=30)
    phone_number_2 = models.CharField(max_length=30, blank=True)

    working_hours = models.TextField()
    lunch_break = models.CharField(max_length=255)
    holiday_information = models.TextField()

    return_exchange_title = models.CharField(max_length=255)
    return_exchange_address = models.TextField()
    return_exchange_description = models.TextField()
    flag_pic= models.ImageField(upload_to="gfors/footer/flags/")

    copyright_text = models.CharField(max_length=255)

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "GFORS Footer"
        verbose_name_plural = "GFORS Footer"


# ============================================================
# Home
# ============================================================
class SeeIngrediens(SingletonModel):
    head_title= models.CharField(max_length=255)
    cta_title= models.CharField(max_length=255)
    ingredients= models.ManyToManyField(Ingredients, related_name="see_ingredients")
    class Meta:
        verbose_name = "GFORS See Ingredients"
        verbose_name_plural = "GFORS See Ingredients"
class SkinCareRoutine(SingletonModel):
    pic_1_title= models.CharField(max_length=255)
    pic_1_description= models.TextField()
    pic_1= models.ImageField(upload_to="gfors/skin_care_routine/")
    pic_1_inner_title= models.CharField(max_length=255)
    pic_1_inner_description= models.TextField()
    pic_2= models.ImageField(upload_to="gfors/skin_care_routine/")
    pic_2_title= models.CharField(max_length=255)
    pic_2_description= models.TextField()
    pic_2_inner_title= models.CharField(max_length=255)
    pic_2_inner_description= models.TextField()
    pic_3= models.ImageField(upload_to="gfors/skin_care_routine/")
    pic_3_title= models.CharField(max_length=255)
    pic_3_description= models.TextField()
    pic_3_inner_title= models.CharField(max_length=255)
    pic_3_inner_description= models.TextField()

class OurBestSellers(SingletonModel):

    cta_title = models.CharField(max_length=255)

    title = models.CharField(max_length=255)
    products = models.ManyToManyField(
        Product,
        related_name="best_sellers"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "GFORS Our Best Sellers"
        verbose_name_plural = "GFORS Our Best Sellers"
class DisplayIngredients(models.Model):
    Headline= models.CharField(max_length=255)
    ingredients= models.ManyToManyField(Ingredients, related_name="display_ingredients")
class OurStoryHome(SingletonModel):
    title= models.CharField(max_length=255)
    bottom_description= models.TextField()
    Korean_origin_title= models.CharField(max_length=255)
    korean_origin_number= models.CharField(max_length=255)
    Korean_origin_description= models.TextField()
    Global_reach_title= models.CharField(max_length=255)
    Global_reach_description= models.TextField()
    Global_reach_number= models.CharField(max_length=255)
    Our_Next_Chapter_title= models.CharField(max_length=255)
    Our_Next_Chapter_description= models.TextField()
    Our_Next_Chapter_number= models.CharField(max_length=255)
    cta_title= models.CharField(max_length=255)
    picture= models.ImageField(upload_to="gfors/our_story_home/")



class RoundTable(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to="gfors/round_table/")
    

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "GFORS Round Table"
        verbose_name_plural = "GFORS Round Table"
class Hero(SingletonModel):

    title = models.CharField(max_length=255)
    video= models.FileField(upload_to="gfors/hero/")
    logo= models.ImageField(upload_to="gfors/hero/")
    sub_logo= models.ImageField(upload_to="gfors/hero/")
    round_tables= models.ManyToManyField(RoundTable, related_name="hero_round_tables")


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "GFORS Hero"
        verbose_name_plural = "GFORS Hero"


# ============================================================
# Contact
# ============================================================
class FAQPicture(SingletonModel):
    image = models.ImageField(upload_to="gfors/faqs/images/")

    def __str__(self):
        return f"FAQ Picture {self.pk}"

    class Meta:
        verbose_name = "FAQ Picture"
        verbose_name_plural = "FAQ Picture"
class ContactFAQ(models.Model):

    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )

    question = models.CharField(max_length=255)

    answer = models.TextField()

    video = models.FileField(
        upload_to="GFORS/faqs/videos/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.question

    class Meta:
        ordering = ["order"]
        verbose_name = "Contact FAQ"
        verbose_name_plural = "Contact FAQs"
    

# ============================================================
# CONTACT PAGE
# ============================================================

class ContactPage(SingletonModel):

    heading = models.TextField()

    image = models.ImageField(
        upload_to="gfors/contact/"
    )

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Contact Page"
        verbose_name_plural = "GFORS Contact Page"




# ============================================================
# CONTACT SUBMISSION
# ============================================================
class ContactSubmissionForm(models.Model):
    
    full_name = models.CharField(max_length=255)

    email = models.EmailField()

    contact_number = models.CharField(max_length=30)

    subject = models.TextField()
    

    message = models.TextField(max_length=5000)
    notes=models.TextField(blank=True, null=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"Contact Submission from {self.full_name} - {self.email}"
class ContactSubmission(SingletonModel):

    main_header=models.CharField(max_length=255)
    form_title=models.CharField(max_length=255)
    form_submission=models.CharField(max_length=255)
    

    pic=models.ImageField(upload_to="gfors/contact/submissions/", blank=True, null=True)

    # ============================================================
    # COMPANY INFORMATION
    # ============================================================

    company_name = models.CharField(max_length=255)

    business_registration_number = models.CharField(max_length=100)

    email = models.EmailField()

    company_address = models.TextField()


    # ============================================================
    # CUSTOMER SUPPORT
    # ============================================================

    customer_support_title = models.CharField(max_length=255)

    customer_support_description = models.CharField(max_length=255)

    phone_number_1 = models.CharField(max_length=30)

    phone_number_2 = models.CharField(
        max_length=30,
        blank=True
    )

    working_hours = models.CharField(max_length=255)

    lunch_break = models.CharField(max_length=255)

    holiday_information = models.TextField()


    # ============================================================
    # RETURN AND EXCHANGE
    # ============================================================

    return_exchange_title = models.CharField(max_length=255)

    return_exchange_address = models.TextField()

    return_exchange_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
       return self.company_name
    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ["-created_at"]




# ============================================================
    # Product Collection Page
# ============================================================
class ProductCollectionPage(SingletonModel):

    title = models.CharField(max_length=255)
    products= models.ManyToManyField(
        Product,
        related_name="collection_page_products"
    )
    description = models.TextField()

    hero_image = models.ImageField(
        upload_to="gfors/products/collection_page/"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "GFORS Product Collection Page"
        verbose_name_plural = "GFORS Product Collection Page"

# ============================================================
#Shaping The Future
# ============================================================

class ShapingTheFuture(SingletonModel):

    main_title = models.CharField(max_length=255)
    background_video= models.FileField(upload_to="gfors/shaping_the_future/")
    title_1= models.CharField(max_length=255)
    icon_1= models.ImageField(upload_to="gfors/shaping_the_future/")
    description_1= models.TextField()
    title_2= models.CharField(max_length=255)
    description_2= models.TextField()
    icon_2= models.ImageField(upload_to="gfors/shaping_the_future/")
    def __str__(self):
        return self.main_title

    class Meta:
        verbose_name = "GFORS Shaping The Future"
        verbose_name_plural = "GFORS Shaping The Future"

# ============================================================
# SYSTEM OF CARE
# ============================================================

class SystemOfCare(SingletonModel):

    logo = models.ImageField(
        upload_to="gfors/system_of_care/"
    )

    subtitle = models.CharField(max_length=255)

    heading = models.CharField(max_length=500)

    researcher_image = models.ImageField(
        upload_to="gfors/system_of_care/"
    )

    # ============================================================
    # INGREDIENTS SELECTION
    # ============================================================

    ingredients_title = models.CharField(max_length=255)

    ingredients_icon = models.ImageField(
        upload_to="gfors/system_of_care/icons/"
    )

    ingredients_image = models.ImageField(
        upload_to="gfors/system_of_care/"
    )

    ingredients_points = models.JSONField(default=list)

    # ============================================================
    # FORMULATE
    # ============================================================

    formulate_title = models.CharField(max_length=255)

    formulate_icon = models.ImageField(
        upload_to="gfors/system_of_care/icons/"
    )

    formulate_items = models.JSONField(default=list)

    # ============================================================
    # TEST AND REFINE
    # ============================================================

    test_refine_title = models.CharField(max_length=255)

    test_refine_icon = models.ImageField(
        upload_to="gfors/system_of_care/icons/"
    )

    test_refine_description = models.TextField()

    test_refine_image = models.ImageField(
        upload_to="gfors/system_of_care/"
    )

    certification_logo_1 = models.ImageField(
        upload_to="gfors/system_of_care/certifications/",
        blank=True,
        null=True
    )

    certification_logo_2 = models.ImageField(
        upload_to="gfors/system_of_care/certifications/",
        blank=True,
        null=True
    )

    certification_logo_3 = models.ImageField(
        upload_to="gfors/system_of_care/certifications/",
        blank=True,
        null=True
    )

    certification_caption = models.CharField(max_length=255)

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS System of Care"
        verbose_name_plural = "GFORS System of Care"



# ============================================================
# Product Details
# ============================================================
class ProductFeatures(models.Model):
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="product_features"
    )
    feature_title= models.CharField(max_length=255)
    feature_description= models.TextField()
    feature_icon= models.ImageField(upload_to="gfors/products/features/")
    def __str__(self):
        return f"{self.product.name} - Features"

    class Meta:
        verbose_name = "Product Feature"
        verbose_name_plural = "Product Features"
class ProductDetailedBenefits(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="product_details"
    )
    # ============================================================
    # Benefits
    # ============================================================
    benefit_alpha_pic= models.ImageField(upload_to="gfors/products/detailed_benefits/")
    benefit_round_pic= models.ImageField(upload_to="gfors/products/detailed_benefits/")
    benefit_small_pic= models.ImageField(upload_to="gfors/products/detailed_benefits/")
    benefit_title= models.CharField(max_length=255)
    benefit_description= models.TextField()
    benefits_with_days= models.JSONField(default=list)
    # ============================================================
    # Ingredients Title and Description
    # ============================================================
    ingredient_title= models.CharField(max_length=255)
    ingredient_description= models.TextField()
    # ============================================================
    # Product Features 
    # ============================================================
    feature_background_pic= models.ImageField(upload_to="gfors/products/detailed_benefits/")
    feature_title= models.CharField(max_length=255)
    # ============================================================
    # Product Certifications
    # ============================================================
    certification_title= models.CharField(max_length=255)
    certification_description= models.TextField()
    certifications= models.ManyToManyField(
        Certification,
        related_name="product_certifications"
    )

    def __str__(self):
        return f"{self.product.name} - Detailed Benefits"

    class Meta:
        verbose_name = "Product Detailed Benefits"
        verbose_name_plural = "Product Detailed Benefits"

# ============================================================
# GALLERY
# ============================================================

class Gallery(SingletonModel):

    label = models.CharField(max_length=100)

    heading = models.CharField(max_length=500)

    description = models.TextField()

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Gallery"
        verbose_name_plural = "GFORS Gallery"


# ============================================================
# GALLERY IMAGE
# ============================================================



class GalleryImage(models.Model):

    gallery = models.ForeignKey(
        Gallery,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="gfors/gallery/"
    )

    order = models.PositiveIntegerField(
        unique=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(15)
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Gallery Image {self.order}"

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"

        ordering = ["order"]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1, order__lte=15),
                name="gfors_gallery_order_range"
            )
        ]


# ============================================================
# 1. BRAND STORY HERO
# ============================================================

class BrandStoryHero(SingletonModel):

    heading = models.CharField(max_length=500)

    description = models.TextField()

    cta_title = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to="gfors/brand_story/hero/"
    )

    image_small_heading = models.CharField(max_length=255)
    image_big_heading = models.CharField(max_length=255)

    overlay_icon = models.ImageField(
        upload_to="gfors/brand_story/hero/icons/"
    )

    overlay_title = models.CharField(max_length=255)

    overlay_description = models.TextField()

    statistics = models.JSONField(default=list)

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Brand Story Hero"
        verbose_name_plural = "GFORS Brand Story Hero"


# ============================================================
# 2. BRAND PHILOSOPHY
# ============================================================

class BrandPhilosophy(SingletonModel):

    label = models.CharField(max_length=100)

    heading = models.CharField(max_length=500)

    image = models.ImageField(
        upload_to="gfors/brand_story/philosophy/"
    )

    image_title = models.CharField(max_length=255)
    accordion_title = models.CharField(max_length=255)
    accordion_description = models.TextField()
    accordion_items = models.JSONField(default=list)

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Brand Philosophy"
        verbose_name_plural = "GFORS Brand Philosophy"


# ============================================================
# 3. BRAND TECHNOLOGY
# ============================================================

class BrandTechnology(SingletonModel):

    label = models.CharField(max_length=100)

    heading = models.CharField(max_length=500)

    description = models.TextField()

    image = models.ImageField(
        upload_to="gfors/brand_story/technology/"
    )

    technology_title = models.CharField(max_length=255)

    technology_description = models.TextField()

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Brand Technology"
        verbose_name_plural = "GFORS Brand Technology"

# ============================================================
# 1. BRAND MISSION AND VISION
# ============================================================

class BrandMissionVision(SingletonModel):

    mission_icon = models.ImageField(
        upload_to="gfors/brand_story/mission/"
    )

    mission_title = models.CharField(max_length=255)

    mission_description = models.TextField()

    mission_heading = models.CharField(max_length=500)

    mission_image = models.ImageField(
        upload_to="gfors/brand_story/mission/"
    )

    vision_icon = models.ImageField(
        upload_to="gfors/brand_story/vision/"
    )

    vision_title = models.CharField(max_length=255)

    vision_description = models.TextField()

    vision_heading = models.CharField(max_length=500)

    vision_image = models.ImageField(
        upload_to="gfors/brand_story/vision/"
    )

    def __str__(self):
        return "GFORS Mission and Vision"

    class Meta:
        verbose_name = "GFORS Mission and Vision"
        verbose_name_plural = "GFORS Mission and Vision"


# ============================================================
# 2. BRAND GLOBAL STANDARDS
# ============================================================

class BrandGlobalStandards(SingletonModel):

    label = models.CharField(max_length=100)

    heading = models.CharField(max_length=500)

    description = models.TextField()

    certifications = models.ManyToManyField(
        Certification,
        related_name="brand_global_standards"
    )

    certification_caption = models.CharField(max_length=255)

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Global Standards"
        verbose_name_plural = "GFORS Global Standards"
# ============================================================
# SUSTAINABILITY
# ============================================================

class Sustainability(SingletonModel):

    label = models.CharField(max_length=100)

    heading = models.CharField(max_length=500)

    icon_1 = models.ImageField(
        upload_to="gfors/sustainability/icons/"
    )
    title_1 = models.CharField(max_length=255)
    description_1 = models.TextField()

    icon_2 = models.ImageField(
        upload_to="gfors/sustainability/icons/"
    )
    title_2 = models.CharField(max_length=255)
    description_2 = models.TextField()

    icon_3 = models.ImageField(
        upload_to="gfors/sustainability/icons/"
    )
    title_3 = models.CharField(max_length=255)
    description_3 = models.TextField()

    def __str__(self):
        return self.heading

    class Meta:
        verbose_name = "GFORS Sustainability"
        verbose_name_plural = "GFORS Sustainability"