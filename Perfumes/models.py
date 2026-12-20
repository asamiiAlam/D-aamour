from django.db import models

# Create your models here.
from django.db import models
from django.utils.text import slugify
from django.db import transaction
#ingredients
class Ingredient(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name

class FragranceFamily(models.Model):

    name = models.CharField(max_length=100, unique=True)
    keywords = models.JSONField(default=list, blank=True)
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
    class Meta:
        verbose_name = "Product Picture"
        verbose_name_plural = "Product Pictures"
    def __str__(self):
        return f"Picture for {self.product.name}"
def get_image_upload_path_of_impressions(instance, filename):
    return f'Impression-Pics/{instance.id}/{filename}'
class Product(models.Model):

    class Gender(models.TextChoices):
        WOMEN = 'women', 'For Women'
        MEN = 'men', 'For Men'
        UNIVERSAL = 'unisex', 'Universal'
    class Mood(models.TextChoices):
        Light='light', 'Light'
        Soft='soft', 'Soft'
        Deep='deep', 'Deep'
    
    ingredients = models.ManyToManyField(
    Ingredient,
    related_name='products',
    blank=True
    )
    description = models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    slug=models.SlugField(

        max_length=255,
        unique=True,
        blank=True,
        null=True,
  
    )

    size=models.IntegerField()
    benefits=models.TextField(blank=True, null=True)
    how_to_use=models.TextField(blank=True, null=True)
    signature_notes = models.JSONField(blank=True,null=True)

    name = models.CharField(max_length=255)

    gender = models.CharField(
        max_length=20,
        choices=Gender.choices,
        default=Gender.UNIVERSAL
    )
    mood= models.CharField(
        max_length=20,
        choices=Mood.choices,
        blank=True,
        null=True
    )

    fragrance_families = models.ManyToManyField(
        FragranceFamily,
        related_name='products',
        blank=True
    )

    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    best_selling=models.BooleanField(default=False)
    new_arrival=models.BooleanField(default=False)
    @transaction.atomic
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.slug:
            self.slug = f"{slugify(self.name)}-{self.pk}"
            super().save(update_fields=['slug'])

    def __str__(self):
        return self.name
class Product_Impression_Section(models.Model):
    product = models.OneToOneField('Product', on_delete=models.CASCADE, related_name='impression_picture')
    impression_title = models.CharField(max_length=255)
    impression_description = models.TextField()
    impression_keywords= models.JSONField()
    signature_notes_count= models.IntegerField()
    fragrance_layers_count= models.IntegerField()
    impression_button_text= models.CharField(max_length=255)
    impression_pic= models.ImageField(upload_to=get_image_upload_path_of_impressions)
    class Meta:
        verbose_name = "Product Impression Section"
        verbose_name_plural = "Product Impression Sections"
      
    def __str__(self):
        return f"Impression Picture for {self.product.name}"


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
   

    description = models.TextField()
  

    product_ingredients = models.JSONField(default=list, blank=True)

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


