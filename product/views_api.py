from rest_framework import generics

from .models import ProductModel, CommentModel
from . import serializers


class ProductListCreateViewApi(generics.ListCreateAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = serializers.ProductSerializer


class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = serializers.ProductSerializer


class CommentCreateViewApi(generics.CreateAPIView):
    queryset = CommentModel.objects.all()
    serializer_class = serializers.CommentSerializer


class CommentRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CommentModel.objects.all()
    serializer_class = serializers.CommentSerializer
