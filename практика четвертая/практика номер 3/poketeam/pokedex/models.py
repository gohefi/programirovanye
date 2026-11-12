
from django.db import models
from django.contrib.auth.models import User

class Pokemon(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    pokeapi_id = models.IntegerField()
    height = models.IntegerField()
    weight = models.IntegerField()
    types = models.JSONField()
    stats = models.JSONField()
    sprite_url = models.URLField(max_length=500)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ('user', 'name')

    def __str__(self):
        return f"{self.name} (Тренер: {self.user.username})"