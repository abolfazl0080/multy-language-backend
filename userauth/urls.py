from django.urls import path
from . import views
from . import views_api
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('signin/', views.SignInView.as_view(), name='sign-in'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('forget-password/', views.ForgetPasswordSendEmail.as_view(), name='forget-password'),
    path('forget-password-change-password/<code>/', views.ForgetPasswordChangePassword.as_view(), name='forget-password-change-password'),
    path('change-password/', views.ChangePassword.as_view(), name='change-password'),
    path('api/user/<int:pk>/', views_api.UserRetrieveUpdateDestroyAPIView.as_view()),
    path('api/forget-password/', views_api.ForgetPasswordCreateViewApi.as_view()),
    path('api/forget-password/<int:pk>/', views_api.ForgetPasswordRetrieveDestroyAPIView.as_view()),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
