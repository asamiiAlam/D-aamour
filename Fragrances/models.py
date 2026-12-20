from django.db import models

# Create your models here.


class SingletonModel(models.Model):

    singleton = models.BooleanField(
        default=True,
        unique=True,
        editable=False
    )

    class Meta:
        abstract = True

        constraints = [
            models.CheckConstraint(
                condition=models.Q(singleton=True),
                name='%(app_label)s_%(class)s_singleton'
            )
        ]

class FragrancePageHero(SingletonModel):

    title = models.CharField(max_length=255)

  

    description = models.TextField()

    background_image = models.ImageField(
        upload_to='fragrance_page/hero/'
    )

    
    keyword_1 = models.CharField(max_length=255, blank=True, null=True)
    keyword_2 = models.CharField(max_length=255, blank=True, null=True)
    keyword_3= models.CharField(max_length=255, blank=True, null=True)
    keyword_4= models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Fragrance Page Hero"



class First_Impression(SingletonModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='fragrance_page/first_impression/')
    the_imprssion=models.TextField()
    the_character=models.TextField()
    what_stays=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "First Impression Section"
    def __str__(self):
        return self.title



class Notes(SingletonModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    fragrance_families = models.ManyToManyField(
        'Perfumes.FragranceFamily',
        related_name='fragrance_notes',
        blank=True
    )
    image_title= models.CharField(max_length=255)
    image = models.ImageField(upload_to='fragrance_page/notes/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "Notes"
    def __str__(self):
        return self.title


class FInd_The_Perfect_Fragrance(SingletonModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    products = models.ManyToManyField(
        'Perfumes.Product',
        related_name='perfect_fragrance'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

#FInd the charadters That Speak for you

class Find_The_Character_That_Speaks_For_You(SingletonModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    product_1= models.ForeignKey(
        'Perfumes.Product',
        on_delete=models.CASCADE,
        related_name='character_product_1'
    )
    product_2= models.ForeignKey(
        'Perfumes.Product',
        on_delete=models.CASCADE,
        related_name='character_product_2'
    )
    product_3= models.ForeignKey(
        'Perfumes.Product',
        on_delete=models.CASCADE,
        related_name='character_product_3'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "Find The Character That Speaks For You"
    def __str__(self):
        return self.title


#Every Sent _BEgins with a Feeling


class Every_Scent_Begins_With_A_Feeling(SingletonModel):
    title = models.CharField(max_length=255)
    products = models.ManyToManyField(
        'Perfumes.Product',
        related_name='every_scent_begins_with_a_feeling'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "Every Scent Begins With A Feeling"
    def __str__(self):
        return self.title


