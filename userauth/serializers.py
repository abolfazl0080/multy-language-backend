from rest_framework import serializers
from .models import User, ForgetPasswordModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        fields= '__all__'
        model= User


class ForgetPasswordSerializer(serializers.ModelSerializer):
    class Meta:
        fields= '__all__'
        model= ForgetPasswordModel
