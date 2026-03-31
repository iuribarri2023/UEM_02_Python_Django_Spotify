from django.db import models

from users.models import User


class MusicPreference(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="music_preference",
    )
    favorite_artists = models.JSONField(default=list, blank=True)
    favorite_songs = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ["user_id"]

    def __str__(self):
        return f"Preferences for {self.user.username}"
