
from Hero.serializers import SingletonModelSerializer

from .models import (
    ContactHero,
    ContactMap,
    Links
)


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
