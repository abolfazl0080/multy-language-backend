from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('api/banner', views.BannerListCreateViewApi.as_view(), name='banner'),
    path('api/banner/<int:pk>', views.BannerRetrieveUpdateDestroyAPIView.as_view(), name='banner-get'),
]
