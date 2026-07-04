from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Profile
        fields = ["id", "username", "email", "company", "role", "preferred_language", "created_at"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    company = serializers.CharField(required=False, allow_blank=True)
    preferred_language = serializers.CharField(required=False, default="it")

    class Meta:
        model = User
        fields = ["username", "email", "password", "company", "preferred_language"]

    def create(self, validated_data):
        company = validated_data.pop("company", "")
        preferred_language = validated_data.pop("preferred_language", "it")
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user, company=company, preferred_language=preferred_language)
        return user

