from django.db import models


class Platform(models.Model):
    name = models.CharField(unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    logo = models.ImageField(
        upload_to='platforms/logos/', default='platforms/logos/default.png', blank=True
    )
