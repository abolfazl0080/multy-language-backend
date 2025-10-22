from django.contrib import admin

from userauth.models import User, ForgetPasswordModel

admin.site.register(User)
admin.site.register(ForgetPasswordModel)
