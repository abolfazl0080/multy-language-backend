from typing import Any
from django.shortcuts import render
from django.views.generic import ListView
from product.models import ProductModel
from .models import BannerModel
from rest_framework import generics
from . import serializers

class HomeView(ListView):
    template_name = 'home/home.html'
    def get_queryset(self):
        filter = self.request.GET.get('filter', '-count_visited')
        try:
            products = ProductModel.objects.order_by(filter)
        except:
            filter = products = ProductModel.objects.order_by('-count_visited')
        return products
    
    def get_context_data(self, **kwargs: Any):
        context = super().get_context_data(**kwargs)
        context['banners'] = BannerModel.objects.all()
        return context
    
class BannerListCreateViewApi(generics.ListCreateAPIView):
    queryset = BannerModel.objects.all()
    serializer_class = serializers.BannerSerializer


class BannerRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BannerModel.objects.all()
    serializer_class = serializers.BannerSerializer
