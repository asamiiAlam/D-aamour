from django.db import models

# Create your models here.

from django.db import models
from Home.models import SingletonModel


class ContactHero(SingletonModel):

    title = models.CharField(max_length=255)

    description = models.TextField()
    title_2 = models.CharField(max_length=255)

    description_2 = models.TextField()

    banner_image = models.ImageField(
        upload_to='contact/hero/'
    )
    lets_talk_image = models.ImageField(
        upload_to='contact/hero/'
    )
   
    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Contact Hero"


class LetsTalk(models.Model):
    
   
    full_name=models.CharField(max_length=255)
    email=models.EmailField()
    subject=models.CharField(max_length=255)
    message=models.TextField()
    patch_note=models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    phone=models.CharField(max_length=20)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Let's Talk"


# Contact Map Section
class ContactMap(SingletonModel):

    email = models.EmailField()

    address = models.TextField()
    

  
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
      return "Contact Information"


class Links(SingletonModel):

    fb_link = models.URLField(blank=True, null=True)
    insta_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    ticktock_link = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Contact Links"