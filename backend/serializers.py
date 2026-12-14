from django.contrib.auth.models import User as DjangoUser
from rest_framework import serializers

class RegisterUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = DjangoUser
        fields = ['username', 'password']

    def create(self, validated_data):
        user = DjangoUser.objects.create_user(**validated_data)
        password = serializers.CharField(write_only=True)
        return user