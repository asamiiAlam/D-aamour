from django.db import models

# Create your models here.

class Hero(models.Model):
    hero_pic = models.ImageField(upload_to="hero_pics/")
    hero_video = models.FileField(upload_to="hero_videos/")
    hero_video_description = models.TextField()
    hero_description = models.TextField()
    logo_pic = models.ImageField(upload_to="logo_pics/")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.pk and Hero.objects.exists():
            raise ValueError("Only one Hero instance is allowed.")

        return super().save(*args, **kwargs)

    def __str__(self):
        return "Homepage Hero"


class Footer(models.Model):
    footer_links= models.JSONField(default=dict)
    footer_logo = models.ImageField(upload_to="footer_logos/")
    address= models.TextField()
    email = models.EmailField()
    fb_link = models.URLField(blank=True, null=True)
    insta_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    ticktock_link = models.URLField(blank=True, null=True)
    daamour_logo= models.ImageField(upload_to="daamour_logo/")


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.pk and Footer.objects.exists():
            raise ValueError("Only one Footer instance is allowed.")

        return super().save(*args, **kwargs)

    def __str__(self):
        return "Footer"


           