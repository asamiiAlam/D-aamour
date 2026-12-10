from django.db import models


# Reusable Singleton Model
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


# Hero Model
class Hero(SingletonModel):

    hero_pic = models.ImageField(upload_to="hero_pics/")
    hero_video = models.FileField(upload_to="hero_videos/")
    hero_video_description = models.TextField()
    hero_description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Homepage Hero"


# Footer Model
class Footer(SingletonModel):

    footer_links = models.JSONField(default=dict)
    footer_logo = models.ImageField(upload_to="footer_logos/")
    address = models.TextField()
    email = models.EmailField()

    fb_link = models.URLField(blank=True, null=True)
    insta_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    ticktock_link = models.URLField(blank=True, null=True)

    daamour_logo = models.ImageField(
        upload_to="daamour_logo/"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Footer"


# Our Recommendations Model
class Our_Recommendations(SingletonModel):

    products = models.ManyToManyField(
        'Perfumes.Product',
        related_name='recommendations'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Our Recommendations"





class BrandStorySection(SingletonModel):

    title = models.CharField(max_length=255)
    description = models.TextField()

    left_image = models.ImageField(
        upload_to='brand_story/left/'
    )

    right_image = models.ImageField(
        upload_to='brand_story/right/'
    )
    feature_1= models.CharField(max_length=255)
    feature_2= models.CharField(max_length=255)
    feature_3= models.CharField(max_length=255)
    feature_4= models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



class Our_best_seller(SingletonModel):

    products = models.ForeignKey(
        'Perfumes.Product',

        on_delete=models.PROTECT,
        related_name='best_sellers'
    )


    Top_keywords= models.JSONField(default=list)
    Heart_keywords= models.JSONField(default=list)
    Base_keywords= models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Our Best Sellers"



class Discover_More_Section(SingletonModel):

    title1 = models.CharField(max_length=255)
    description1 = models.TextField()
    title2 = models.CharField(max_length=255)
    description2 = models.TextField()
    image = models.ImageField(
        upload_to='discover_more/'
    )
    small_img1 = models.ImageField(
        upload_to='discover_more/small1/')


    small_img2 = models.ImageField(
        upload_to='discover_more/small2/')

    small_img3 = models.ImageField(
        upload_to='discover_more/small3/')


    keywords1= models.JSONField(default=list)


    

    def __str__(self):
        return self.title