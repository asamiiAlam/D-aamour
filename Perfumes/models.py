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
def get_image_upload_path_of_impressions(instance, filename):
    return f'Impression-Pics/{instance.id}/{filename}'
class Product(models.Model):

    class Gender(models.TextChoices):
        WOMEN = 'women', 'For Women'
        MEN = 'men', 'For Men'
        UNIVERSAL = 'unisex', 'Universal'
    description = models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    
    size=models.IntegerField()
    benefits=models.TextField(blank=True, null=True)
    how_to_use=models.TextField(blank=True, null=True)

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

    #impression_section
    impression_title = models.CharField(max_length=255)
    impression_description = models.TextField()
    impression_keywords= models.JSONField()
    impression_button_text= models.CharField(max_length=255)
    impression_pic= models.ImageField(upload_to=get_image_upload_path_of_impressions, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    best_selling=models.BooleanField(default=False)
    new_arrival=models.BooleanField(default=False)

    def __str__(self):
        return self.name


def get_layer_image_upload_path(instance, filename):
    return f'fragrance_layer_pictures/{instance.product.id}/{filename}'
class ProductFragranceLayer(models.Model):

    class LayerType(models.TextChoices):
        TOP = 'top', 'Top Notes'
        HEART = 'heart', 'Heart Notes'
        BASE = 'base', 'Base Notes'
    small_pic= models.ImageField(upload_to=get_layer_image_upload_path, blank=True, null=True)
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='fragrance_layers'
    )

    layer_type = models.CharField(
        max_length=10,
        choices=LayerType.choices
    )
    title= models.CharField(max_length=255)
    keyword = models.CharField()

    description = models.TextField()
  

    notes = models.JSONField(default=list, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['product', 'layer_type'],
                name='unique_product_fragrance_layer'
            )
        ]

    def __str__(self):
        return f"{self.product.name} - {self.get_layer_type_display()}"

class Discover_Layer_pictures(models.Model):
    product= models.OneToOneField(Product, on_delete=models.CASCADE, related_name='discover_layer_pictures')
    image = models.ImageField(upload_to='discover_layer_pictures/')
    class Meta:
        verbose_name = "Discover Layer Picture"
        verbose_name_plural = "Discover Layer Pictures"
     
    def __str__(self):
        return f"Discover Picture for {self.product.name}"


