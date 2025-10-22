from typing import Iterable
from django.db import models
from django.contrib.auth.models import AbstractUser
from product.models import ProductModel
from django.utils.crypto import get_random_string


class User(AbstractUser):
    basket = models.ManyToManyField(ProductModel, related_name='user_baskets')
    likes = models.ManyToManyField(ProductModel, related_name='user_likes')


class ForgetPasswordModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=32, default=get_random_string(length=32))
    created = models.DateTimeField(auto_now_add=True, null=True)

    def save(self, *args, **kwargs) -> None:
        filter_user = ForgetPasswordModel.objects.filter(user=self.user)
        if filter_user:
                for forget in filter_user:
                    forget.delete()
        return super().save(*args, **kwargs)
