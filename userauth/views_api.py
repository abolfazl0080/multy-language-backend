from rest_framework import generics

from .models import User, ForgetPasswordModel
from . import serializers


class UserRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = serializers.UserSerializer


class ForgetPasswordCreateViewApi(generics.CreateAPIView):
    queryset = ForgetPasswordModel.objects.all()
    serializer_class = serializers.ForgetPasswordSerializer


class ForgetPasswordRetrieveDestroyAPIView(generics.RetrieveDestroyAPIView):
    queryset = ForgetPasswordModel.objects.all()
    serializer_class = serializers.ForgetPasswordSerializer
