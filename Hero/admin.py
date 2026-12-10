from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Hero, Footer, Our_Recommendations,Discover_More_Section, BrandStorySection, Our_best_seller
class HeroAdmin(admin.ModelAdmin):
    list_display = ('hero_pic', 'hero_video', 'hero_video_description', 'hero_description', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
   
        if Hero.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Hero, HeroAdmin)

class FooterAdmin(admin.ModelAdmin):
    list_display = ( 'footer_logo', 'address', 'email','footer_links', 'fb_link', 'insta_link', 'twitter_link', 'ticktock_link', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
        if Footer.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Footer, FooterAdmin)

class OurRecommendationsAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
        if Our_Recommendations.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Our_Recommendations, OurRecommendationsAdmin)

class BrandStorySectionAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
        if BrandStorySection.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(BrandStorySection, BrandStorySectionAdmin)

class OurBestSellerAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    def has_add_permission(self, request):
        if Our_best_seller.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Our_best_seller, OurBestSellerAdmin)



class DiscoverMoreSectionAdmin(admin.ModelAdmin):
    list_display = ('id',)
   

    def has_add_permission(self, request):
        if Discover_More_Section.objects.exists():
            return False
        return super().has_add_permission(request)
admin.site.register(Discover_More_Section, DiscoverMoreSectionAdmin)