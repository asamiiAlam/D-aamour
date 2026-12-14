from django.contrib import admin

# Register your models here.
from . models import FragranceFamily,Product, ProductFragranceLayer
from django.contrib import admin
from .models import FragranceFamily, Product_Impression_Section,Product,Product_Pictures,Discover_Layer_pictures


class FragranceFamilyAdmin(admin.ModelAdmin):
    

    list_display = ('name',)
    


admin.site.register(FragranceFamily, FragranceFamilyAdmin)



class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_fragrance_families', 'description', 'price', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    @admin.display(description='Fragrance Families')
    def get_fragrance_families(self, obj):
        return ", ".join([family.name for family in obj.fragrance_families.all()])
admin.site.register(Product, ProductAdmin)


class ProductFragranceLayerAdmin(admin.ModelAdmin):
    list_display = ('product', 'layer_type', 'title')
    list_filter = ('layer_type',)

admin.site.register(ProductFragranceLayer, ProductFragranceLayerAdmin)


class Discover_Layer_picturesAdmin(admin.ModelAdmin):
    list_display = ('product', 'image')

admin.site.register(Discover_Layer_pictures, Discover_Layer_picturesAdmin)




class Product_Impression_SectionAdmin(admin.ModelAdmin):
    list_display = ('product', 'impression_title', 'impression_description', 'impression_button_text')

admin.site.register(Product_Impression_Section, Product_Impression_SectionAdmin)


class Product_PicturesAdmin(admin.ModelAdmin):
    list_display = ('product', 'image')
admin.site.register(Product_Pictures, Product_PicturesAdmin)