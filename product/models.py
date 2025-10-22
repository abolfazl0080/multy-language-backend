from django.db import models
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields


class IpVisitModel(models.Model):
    ip = models.GenericIPAddressField(_('ip'))


class ProductModel(TranslatableModel):
    translations = TranslatedFields(
        title = models.CharField(_('title'), max_length=150),
        description = models.TextField(_('description'))
    )
    image = models.ImageField(_('image'), upload_to='product/')
    price = models.IntegerField(_('price'), default=0)
    published = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    visited = models.ManyToManyField(IpVisitModel, blank=True, editable=False)
    likes = models.IntegerField(_('likes'), default=0, editable=False)
    count_visited = models.IntegerField(default=0, editable=False)
    
    def save(self, *args, **kwargs):
        try:
            self.count_visited = len(self.visited.all())
        except:
            pass
        print(self.count_visited)
        return super().save(*args, **kwargs)

    class Meta:
        verbose_name = _('product')
        verbose_name_plural = _('products')

    def __str__(self) -> str:
        return self.title


class CommentModel(models.Model):
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='comments', verbose_name=_('product'))
    text = models.TextField(_('text'))
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = _('comment')
        verbose_name_plural = _('comments')

    def __str__(self) -> str:
        return self.text[0:10]
    
