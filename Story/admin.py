
from django.contrib import admin

from .models import (
    StoryHero,
    StoryFeeling,
    StoryBoundaries,
    From_An_IDea_To_A_Expression,
    A_World_Shaped_By_Scent
)


# Reusable Singleton Admin
class SingletonAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# STORY HERO
@admin.register(StoryHero)
class StoryHeroAdmin(SingletonAdmin):

    list_display = (
        'title',
        'updated_at',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


# STARTED WITH A FEELING
@admin.register(StoryFeeling)
class StoryFeelingAdmin(SingletonAdmin):

    list_display = (
        'title',
        'fragrances_count',
        'updated_at',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


# FRAGRANCE WITHOUT BOUNDARIES
@admin.register(StoryBoundaries)
class StoryBoundariesAdmin(SingletonAdmin):

    list_display = (
        'title_1',
        'title_2',
        'title_3',
        'updated_at',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


# FROM AN IDEA TO AN EXPRESSION
@admin.register(From_An_IDea_To_A_Expression)
class StoryExpressionAdmin(SingletonAdmin):

    list_display = (
        'page_title',
        'title_1',
        'title_2',
        'title_3',
        'title_4',
    )


# A WORLD SHAPED BY SCENT
@admin.register(A_World_Shaped_By_Scent)
class StoryWorldAdmin(SingletonAdmin):

    list_display = (
        'page_title',
    )
