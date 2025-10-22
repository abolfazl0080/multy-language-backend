from django.contrib import admin
from parler.admin import TranslatableAdmin
from .models import ProductModel, CommentModel, IpVisitModel

admin.site.register(ProductModel, TranslatableAdmin)
admin.site.register(CommentModel)
admin.site.register(IpVisitModel)
