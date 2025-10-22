from rest_framework import serializers
from .models import BannerModel

class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = BannerModel