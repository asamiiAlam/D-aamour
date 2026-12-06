from django.db import models

# Create your models here.
from django.db import models


class FragranceFamily(models.Model):

    name = models.CharField(max_length=100, unique=True)
    title= models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    picture= models.ImageField(upload_to='fragrance_family_pictures/', blank=True, null=True)
    class Meta:
        verbose_name = "Fragrance Family"
        verbose_name_plural = "Fragrance Families"
    def __str__(self):
        return self.name

def get_image_upload_pathof_all_products(instance, filename):
    return f'product_pictures/{instance.product.id}/{filename}'



class Product_Pictures(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='pictures')
    image = models.ImageField(upload_to=get_image_upload_pathof_all_products)

    def __str__(self):
        return f"Picture for {self.product.name}"

class Product(models.Model):

    class Gender(models.TextChoices):
        WOMEN = 'women', 'For Women'
        MEN = 'men', 'For Men'
        UNIVERSAL = 'unisex', 'Universal'
    description = models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    
    size=models.IntegerField()
    

    name = models.CharField(max_length=255)

    gender = models.CharField(
        max_length=20,
        choices=Gender.choices,
        default=Gender.UNIVERSAL
    )

    fragrance_families = models.ManyToManyField(
        FragranceFamily,
        related_name='products',
        blank=True
    )
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name