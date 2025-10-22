from rest_framework import serializers
from .models import ProductModel, CommentModel
from parler_rest.fields import TranslatedFieldsField
from parler_rest.serializers import TranslatableModelSerializer


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        fields= '__all__'
        model= CommentModel


class ProductSerializer(TranslatableModelSerializer):
    comments = serializers.SerializerMethodField('get_comments')
    translations = TranslatedFieldsField(shared_model=ProductModel)
    class Meta:
        fields= '__all__'
        model= ProductModel

    def get_comments(self, obj):
        comments = CommentSerializer(obj.comments.all(), many=True)
        return comments.data
