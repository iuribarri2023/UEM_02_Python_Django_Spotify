from django.contrib import admin

from .models import MusicPreference


@admin.register(MusicPreference)
class MusicPreferenceAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "display_artists", "display_songs")
    search_fields = ("user__username",)

    @admin.display(description="Favorite artists")
    def display_artists(self, obj):
        return ", ".join(obj.favorite_artists)

    @admin.display(description="Favorite songs")
    def display_songs(self, obj):
        return ", ".join(obj.favorite_songs)
