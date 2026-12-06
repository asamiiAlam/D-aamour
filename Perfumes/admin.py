from django.contrib import admin

# Register your models here.
from . models import FragranceFamily,Product
from django.contrib import admin
from .models import FragranceFamily, Product,Product_Pictures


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


