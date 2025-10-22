from django.urls import path
from . import views
from . import views_api

urlpatterns = [
    path('add-basket/', views.add_basket, name='add-basket'),
    path('<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('basket/', views.BasketView.as_view(), name='basket'),
    path('add-like/', views.add_like, name='add-like'),
    path('add-comment/', views.add_comment, name='add-comment'),
    path('api/', views_api.ProductListCreateViewApi.as_view()),
    path('api/<int:pk>/', views_api.ProductRetrieveUpdateDestroyAPIView.as_view()),
    path('api/comment/', views_api.CommentCreateViewApi.as_view()),
    path('api/comment/<int:pk>/', views_api.CommentRetrieveUpdateDestroyAPIView.as_view()),
]
