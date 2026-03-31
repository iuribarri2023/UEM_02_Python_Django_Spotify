from django.db import models


class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)

    class Meta:
        ordering = ["username"]

    def __str__(self):
        return self.username
