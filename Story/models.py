from django.db import models

# Create your models here.
from Home.models import SingletonModel



# Story Hero Section
class StoryHero(SingletonModel):

    title = models.CharField(max_length=255)

    description = models.TextField()

    background_image = models.ImageField(
        upload_to='story/hero/'
    )

    button_text = models.CharField(max_length=100)

   

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Story Hero"


# Started With a Feeling Section
class StoryFeeling(SingletonModel):

    title = models.CharField(max_length=255)

    description = models.TextField()

    image = models.ImageField(
        upload_to='story/feeling/'
    )
    fragrances_count=models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Story - Started With a Feeling"




# Fragrance Without Boundaries Section
class StoryBoundaries(SingletonModel):

    title_1 = models.CharField(max_length=255)
    description_1 = models.TextField()
    title_2= models.CharField(max_length=255)
    description_2 = models.TextField()
    title_3= models.CharField(max_length=255)
    description_3 = models.TextField()
    pic_1= models.ImageField(
        upload_to='story/boundaries/'
    )
    pic_2= models.ImageField(
        upload_to='story/boundaries/'
    )
    pic_3= models.ImageField(
        upload_to='story/boundaries/'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Fragrance Without Boundaries"



class From_An_IDea_To_A_Expression(SingletonModel):

    page_title = models.CharField(max_length=255)

    title_1 = models.CharField(max_length=255)
    description_1 = models.TextField()
    title_2=models.CharField(max_length=255)
    description_2=models.TextField()
    title_3=models.CharField(max_length=255)
    description_3=models.TextField()
    title_4=models.CharField(max_length=255)
    description_4=models.TextField(max_length=1000)
    main_pic= models.ImageField(
        upload_to='story/expression/'
    )
    small_pic_1= models.ImageField(
        upload_to='story/expression/'
    )
    small_pic_2= models.ImageField(
        upload_to='story/expression/'
    )
    class Meta:
        verbose_name_plural = "From An Idea To An Expression"


class A_World_Shaped_By_Scent(SingletonModel):

    page_title = models.CharField(max_length=255)

 
    description= models.TextField()
   

    pic_1= models.ImageField(
        upload_to='story/world/'
    )
    pic_2= models.ImageField(
        upload_to='story/world/'
    )
    pic_3= models.ImageField(
        upload_to='story/world/'
    )
    class Meta:
        verbose_name_plural = "A World Shaped By Scent"