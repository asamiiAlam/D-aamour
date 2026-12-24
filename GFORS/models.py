from django.db import models
from Home.models import SingletonModel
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
    name = models.CharField(max_length=255)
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
    display_pic= models.ImageField(upload_to="gfors/ingredients/display_pics/", blank=True, null=True)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ingredient"
        verbose_name_plural = "Ingredients"
# ============================================================
# PRODUCT
# ============================================================
from django.core.validators import MinValueValidator
from decimal import Decimal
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

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    size = models.CharField(max_length=100)
    size_unit = models.CharField(max_length=50)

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
                fields=["product", "size"],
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
class OurBestSellers(SingletonModel):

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
    description= models.TextField()
    Korean_origin_title= models.CharField(max_length=255)
    Korean_origin_description= models.TextField()
    Global_reach_title= models.CharField(max_length=255)
    Global_reach_description= models.TextField()
    Our_Next_Chapter_title= models.CharField(max_length=255)
    Our_Next_Chapter_description= models.TextField()
    cta_title= models.CharField(max_length=255)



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

class ContactFAQ(models.Model):


    order=models.PositiveIntegerField(default=0)
    question=models.CharField(max_length=255)
    answer=models.TextField()
    video=models.FileField(upload_to='GFORS/faqs/videos/', blank=True, null=True)
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "FAQS"

class ConactPic(models.Model):
    image=models.ImageField(upload_to='GFORS/contact/images/')
    class Meta:
        verbose_name = "Contact Image"
        verbose_name_plural = "Contact Images"
# ============================================================
# CONTACT PAGE
# ============================================================

class ContactPage(SingletonModel):

    heading = models.TextField()

    form_title = models.CharField(max_length=255)

    form_description = models.TextField()

    image = models.ImageField(
        upload_to="gfors/contact/"
    )

    def __str__(self):
        return self.form_title

    class Meta:
        verbose_name = "GFORS Contact Page"
        verbose_name_plural = "GFORS Contact Page"


# ============================================================
# CONTACT SUBJECT
# ============================================================

class ContactSubject(models.Model):

    name = models.CharField(
        max_length=255,
        unique=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Contact Subject"
        verbose_name_plural = "Contact Subjects"
        ordering = ["id"]


# ============================================================
# CONTACT SUBMISSION
# ============================================================

class ContactSubmission(models.Model):

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    )
    title=models.CharField(max_length=255)
    subtitle=models.CharField(max_length=255)

    full_name = models.CharField(max_length=255)

    email = models.EmailField()

    contact_number = models.CharField(max_length=30)

    subject = models.ForeignKey(
        ContactSubject,
        on_delete=models.PROTECT,
        related_name="submissions"
    )

    message = models.TextField(max_length=5000)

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
        return f"{self.full_name} - {self.subject.name}"

    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ["-created_at"]

