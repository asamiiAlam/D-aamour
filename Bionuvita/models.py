from django.db import models

# Create your models here.

from django.db import models
from django.utils.text import slugify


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
class BinouvitaProduct(models.Model):

    name = models.CharField(
        max_length=255
    )

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True
    )

    description = models.TextField(
        blank=True,
        null=True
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





#Certifications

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
        return self.name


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
                fields=["product", "title","position"],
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
                fields=['product', 'question','order'],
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
    represtative_name=models.CharField(max_length=255)
    position=models.CharField(max_length=255)
    image=models.ImageField(upload_to='binouvita/representatives/')

    
