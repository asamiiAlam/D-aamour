
from Home.serializers import SingletonModelSerializer

from .models import (
    StoryHero,
    StoryFeeling,
    StoryBoundaries,
    From_An_IDea_To_A_Expression,
    A_World_Shaped_By_Scent
)


# STORY HERO
class StoryHeroSerializer(SingletonModelSerializer):

    class Meta:
        model = StoryHero
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# STARTED WITH A FEELING
class StoryFeelingSerializer(SingletonModelSerializer):

    class Meta:
        model = StoryFeeling
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# FRAGRANCE WITHOUT BOUNDARIES
class StoryBoundariesSerializer(SingletonModelSerializer):

    class Meta:
        model = StoryBoundaries
        exclude = ['singleton']
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# FROM AN IDEA TO AN EXPRESSION
class StoryExpressionSerializer(SingletonModelSerializer):

    class Meta:
        model = From_An_IDea_To_A_Expression
        exclude = ['singleton']
        read_only_fields = ['id']


# A WORLD SHAPED BY SCENT
class StoryWorldSerializer(SingletonModelSerializer):

    class Meta:
        model = A_World_Shaped_By_Scent
        exclude = ['singleton']
        read_only_fields = ['id']
