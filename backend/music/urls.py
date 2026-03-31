from django.urls import path
from .views import (
    FavoriteArtistSpotifyView,
    FavoriteSongSpotifyView,
    MusicPreferenceDetailView,
)

urlpatterns = [
    path(
        "users/<int:user_id>/preferences/",
        MusicPreferenceDetailView.as_view(),
        name="music-preferences",
    ),
    path(
        "users/<int:user_id>/spotify/artist/",
        FavoriteArtistSpotifyView.as_view(),
        name="spotify-artist",
    ),
    path(
        "users/<int:user_id>/spotify/song/",
        FavoriteSongSpotifyView.as_view(),
        name="spotify-song",
    ),
]
