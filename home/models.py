from django.db import models
from django.utils.translation import gettext_lazy as _


class BannerModel(models.Model):
    image = models.ImageField(_('image'), upload_to='banner/')
    link = models.URLField(_('link'))
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('banner')
        verbose_name_plural = _('banners')
