
from rest_framework import serializers

from Home.serializers import SingletonModelSerializer

from .models import (
    ContactHero,
    ContactMap,
    Links,
    LetsTalk
)

#Lets Talk Serializer
class LetsTalkSerializerForHome(serializers.ModelSerializer):
    class Meta:
        model = LetsTalk
        exclude=['patch_note']

class LetsTalkSerializerforDashboard(serializers.ModelSerializer):
    class Meta:
        model = LetsTalk
        fields = '__all__'

        read_only_fields = [
            'full_name',
            'email',
            'subject',
            'message',
            'phone'
        ]

# CONTACT HERO
class ContactHeroSerializer(SingletonModelSerializer):

    class Meta:
        model = ContactHero
        exclude = ['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# CONTACT INFORMATION
class ContactMapSerializer(SingletonModelSerializer):

    class Meta:
        model = ContactMap
        exclude = ['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]


# SOCIAL LINKS
class LinksSerializer(SingletonModelSerializer):

    class Meta:
        model = Links
        exclude = ['singleton']

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
