from django.db import models

# Create your models here.

from django.db import models
from django.utils.text import slugify
from Fragrances.models import SingletonModel

class BinouvitaCategory(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


class BinouvitaConcern(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    image = models.ImageField(
        upload_to='binouvita/concerns/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


class BinouvitaIngredient(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name

class BinouvitaProductImages(models.Model):
    product = models.ForeignKey('BinouvitaProduct', on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='binouvita/product_images/')

    def __str__(self):
        return f"Image for {self.product.name}"
class BinouvitaCertification(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    image = models.ImageField(
        upload_to='binouvita/certifications/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name



class BinouvitaProduct(models.Model):

    name = models.CharField(
        max_length=255
    )
    benefits=models.JSONField(blank=True, null=True)
    how_to_use=models.JSONField(blank=True, null=True)
    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )
    certificates=models.ManyToManyField(
        BinouvitaCertification,
        related_name='products',
        blank=True
    )
    category = models.ForeignKey(
        BinouvitaCategory,
        on_delete=models.PROTECT,
        related_name='products'
    )

    concerns = models.ManyToManyField(
        BinouvitaConcern,
        related_name='products',
        blank=True
    )

    ingredients = models.ManyToManyField(
        BinouvitaIngredient,
        related_name='products',
        blank=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    
    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        if not self.slug:
            self.slug = f"{slugify(self.name)}-{self.pk}"

            super().save(update_fields=['slug'])

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
#product highlights
class ProductHighlight(models.Model):
    product = models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='highlights'
    )

    icon = models.ImageField(
        upload_to='product_highlights/'
    )

    title = models.CharField(max_length=150)

    def __str__(self):
        return self.title



#Certifications



#ways to enjoy
class WaysToEnjoy(models.Model):

    product=models.OneToOneField(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='ways_to_enjoy'
    )
    title_1=models.CharField(max_length=255)
    description_1=models.TextField()
    pic_1=models.ImageField(upload_to='binouvita/ways_to_enjoy/')
    title_2=models.CharField(max_length=255)
    description_2=models.TextField()
    pic_2=models.ImageField(upload_to='binouvita/ways_to_enjoy/')
    title_3=models.CharField(max_length=255)
    description_3=models.TextField()
    pic_3=models.ImageField(upload_to='binouvita/ways_to_enjoy/')
    title_4=models.CharField(max_length=255)
    description_4=models.TextField()
    pic_4=models.ImageField(upload_to='binouvita/ways_to_enjoy/')


    def __str__(self):
        return f"{self.product.name} - Ways To Enjoy"


class BottleDetails(models.Model):

    product = models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name="bottle_details"
    )

    title = models.CharField(max_length=255)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=3
    )

    unit = models.CharField(max_length=50, blank=True)

    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["position", "id"]

        constraints = [
            models.UniqueConstraint(
                fields=["product", "position"],
                name="unique_product_bottle_detail"
            )
        ]

    def __str__(self):
        return f"{self.product.name} - {self.title}"


class FAQ(models.Model):

    product=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='faqs'
    )
    order=models.PositiveIntegerField(default=0)
    question=models.CharField(max_length=255)
    answer=models.TextField()
    video=models.FileField(upload_to='binouvita/faqs/videos/', blank=True, null=True)
    class Meta:
        ordering = ['order', 'id']
        constraints = [
            models.UniqueConstraint(
                fields=['product','order'],
                name='unique_product_faq'
            )
        ]

class TrustedBySectionForProduct(models.Model):

    product=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='trusted_by_section'
    )
    testimony=models.TextField()
    video=models.FileField(upload_to='binouvita/trusted_by/videos/', blank=True, null=True)


class RepresentativeOfProduct(models.Model):
    title=models.CharField(max_length=255)
    description=models.TextField()

    product=models.OneToOneField(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='representatives'
    )
    representative_name=models.CharField(max_length=255)
    position=models.CharField(max_length=255)
    image=models.ImageField(upload_to='binouvita/representatives/')

    
#class home page section for binouvita
class Hero(SingletonModel):
    title=models.CharField(max_length=255)
    product_1=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='hero_product_1'
    )
    product_2=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='hero_product_2'
    )
    product_3=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='hero_product_3'
    )

    banner_video=models.FileField(upload_to='binouvita/hero/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return "Binouvita Hero"



#Footer
class BionuvitaFooter(SingletonModel):

    # Contact
    email_1 = models.EmailField()
    email_2 = models.EmailField(blank=True, null=True)
    address = models.TextField()

    # Support
    support_links = models.JSONField(
        default=list,
        blank=True
    )

    # Legal
    legal_links = models.JSONField(
        default=list,
        blank=True
    )

    # Center Brand Section
    logo = models.ImageField(
        upload_to='bionuvita/footer/'
    )

    description = models.TextField()

  
    # Social Media
    fb_link = models.URLField(blank=True, null=True)
    insta_link = models.URLField(blank=True, null=True)
    tiktok_link = models.URLField(blank=True, null=True)
    youtube_link = models.URLField(blank=True, null=True)

    # Copyright
    copyright_text = models.CharField(max_length=255)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta(SingletonModel.Meta):
        verbose_name = "Bionuvita Footer"
        verbose_name_plural = "Bionuvita Footer"

    def __str__(self):
        return "Bionuvita Footer"


#Contact Us Section
from django.db import models
from Home.models import SingletonModel


class BionuvitaContactInfo(SingletonModel):

    # Section Content
    title = models.CharField(max_length=255)
    description = models.TextField()

    # Location
    address = models.TextField()

    # Email
    email_1 = models.EmailField()
    email_2 = models.EmailField(
        blank=True,
        null=True
    )

    # Social Media
    social_media_title = models.CharField(
        max_length=255,
        default="Follow our social media"
    )

    fb_link = models.URLField(blank=True, null=True)
    insta_link = models.URLField(blank=True, null=True)
    tiktok_link = models.URLField(blank=True, null=True)
    youtube_link = models.URLField(blank=True, null=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta(SingletonModel.Meta):
        verbose_name = "Bionuvita Contact Information"
        verbose_name_plural = "Bionuvita Contact Information"

    def __str__(self):
        return self.title


#form 
class BinouvitaContactFormSubmission(models.Model):

    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    notes = models.TextField(blank=True, null=True)
    is_read = models.BooleanField(default=False)
  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
       return f"Contact Form Submission from {self.first_name} {self.last_name}"



class Shops(models.Model):

    name = models.CharField(max_length=255)
    pic=models.ImageField(upload_to='binouvita/shops/')
    website = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
class FindUsOn(SingletonModel):

    title = models.CharField(max_length=255)
    description = models.TextField()
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta(SingletonModel.Meta):
        verbose_name = "Find Us On Section"
        verbose_name_plural = "Find Us On Section"

    def __str__(self):
        return self.title


class WellnessNeeds(SingletonModel):

    title = models.CharField(max_length=255)
    description = models.TextField()
    # Timestamps
    pic_1=models.ImageField(upload_to='binouvita/wellness_needs/')
    pic_2=models.ImageField(upload_to='binouvita/wellness_needs/')
    pic_3=models.ImageField(upload_to='binouvita/wellness_needs/')
    pic_4=models.ImageField(upload_to='binouvita/wellness_needs/')
  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta(SingletonModel.Meta):
        verbose_name = "Wellness Needs Section"
        verbose_name_plural = "Wellness Needs Section"

    def __str__(self):
        return self.title


class OurProducts(SingletonModel):

    title=models.CharField(max_length=255)
    subtitle=models.TextField()
    product_1=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='our_products_product_1'
    )
    product_2=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='our_products_product_2'
    )
    product_3=models.ForeignKey(
        BinouvitaProduct,
        on_delete=models.CASCADE,
        related_name='our_products_product_3'
    )

    class Meta(SingletonModel.Meta):
        verbose_name = "Our Products Section"
        verbose_name_plural = "Our Products Section"

    def __str__(self):
        return self.title

    
class OurStory(SingletonModel):

    title=models.CharField(max_length=255)
    description=models.TextField()
    story_pic=models.ImageField(upload_to='binouvita/our_story/')
    class Meta(SingletonModel.Meta):
        verbose_name = "Our Story Section"
        verbose_name_plural = "Our Story Section"

    def __str__(self):
        return self.title


class OurProcess(SingletonModel):

    title=models.CharField(max_length=255)
    description=models.TextField()
    step_1_title=models.CharField(max_length=255)
    step_1_description=models.TextField()
    step_1_pic=models.ImageField(upload_to='binouvita/our_process/')
    
    step_2_title=models.CharField(max_length=255)
    step_2_description=models.TextField()
    step_2_pic=models.ImageField(upload_to='binouvita/our_process/')
    
    step_3_title=models.CharField(max_length=255)
    step_3_description=models.TextField()
    step_3_pic=models.ImageField(upload_to='binouvita/our_process/')

    step_4_title=models.CharField(max_length=255)
    step_4_description=models.TextField()
    step_4_pic=models.ImageField(upload_to='binouvita/our_process/')
            
    background_pic=models.ImageField(upload_to='binouvita/our_process/')
    
    class Meta(SingletonModel.Meta):
        verbose_name = "Our Process Section"
        verbose_name_plural = "Our Process Section"

    def __str__(self):
        return self.title



class QualityPromiseDetails(SingletonModel):

  background_image=models.ImageField(upload_to='binouvita/quality_promise/')
  title_1=models.CharField(max_length=255)
  description_1=models.TextField()
  small_image_1=models.ImageField(upload_to='binouvita/quality_promise/')
  title_2=models.CharField(max_length=255)
  description_2=models.TextField()
  
  small_image_2=models.ImageField(upload_to='binouvita/quality_promise/')
  title_3=models.CharField(max_length=255)
  description_3=models.TextField()
  
  small_image_3=models.ImageField(upload_to='binouvita/quality_promise/')


class BannersForHome(SingletonModel):

    banner_1=models.ImageField(upload_to='binouvita/banners/')
    banner_2=models.ImageField(upload_to='binouvita/banners/')
    banner_3=models.ImageField(upload_to='binouvita/banners/')
    banner_4=models.ImageField(upload_to='binouvita/banners/')
    banner_1_title=models.CharField(max_length=255)
    banner_2_title=models.CharField(max_length=255)
    banner_3_title=models.CharField(max_length=255)
    banner_4_title=models.CharField(max_length=255)
    banner_1_description=models.TextField()
    banner_2_description=models.TextField()
    banner_3_description=models.TextField()
    banner_4_description=models.TextField()
    class Meta(SingletonModel.Meta):
        verbose_name = "Home Banner Section"
        verbose_name_plural = "Home Banner Section"

    def __str__(self):
        return "Home Banner Section"
