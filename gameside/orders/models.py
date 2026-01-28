import uuid

from django.conf import settings
from django.db import models


class Order(models.Model):
    class Status(models.IntegerChoices):
        INITIATED = 1
        CONFIRMED = 2
        PAID = 3
        CANCELLED = -1

    status = models.SmallIntegerField(choices=Status, default=Status.INITIATED)
    key = models.UUIDField(unique=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name='orders', on_delete=models.CASCADE
    )
    games = models.ManyToManyField('games.Game', related_name='orders', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def status_to_str(self):
        return self.get_status_display()

    def get_key(self):
        return str(self.key) if self.status == self.Status.PAID else None

    @property
    def price(self):
        return sum(game.price for game in self.games.all()) or 0.00
