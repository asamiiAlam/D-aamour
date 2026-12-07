from rest_framework import serializers

from . models import Hero,Footer
class         HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model=Hero
        fields='__all__'
    def create(self, validated_data):
        if Hero.objects.exists():
            raise serializers.ValidationError("Only one Hero instance is allowed.")
        return super().create(validated_data)


class FooterSerializer(serializers.ModelSerializer):
    class Meta:
        model=Footer
        fields='__all__'
    def create(self, validated_data):
        if Footer.objects.exists():
            raise serializers.ValidationError("Only one Footer instance is allowed.")
        return super().create(validated_data)

    def validate_footer_links(self, value):
        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Footer links must be a JSON object."
            )
        return value

    def validate_footer_social_links(self, value):
        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Footer social links must be a JSON object."
            )
        return value
