from unittest.mock import patch

from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User

from .models import MusicPreference


class MusicPreferenceApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create(username="ana", email="ana@example.com")

    def test_create_preferences(self):
        response = self.client.post(
            f"/api/users/{self.user.id}/preferences/",
            {
                "favorite_artists": ["Vetusta Morla", "Txarango"],
                "favorite_songs": ["Copenhague", "Musica"],
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["favorite_artists"][0], "Vetusta Morla")

    def test_preferences_require_at_least_one_value(self):
        response = self.client.post(
            f"/api/users/{self.user.id}/preferences/",
            {
                "favorite_artists": [],
                "favorite_songs": [],
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @patch("music.views.SpotifyClient.search")
    def test_lookup_artist_on_spotify(self, mocked_search):
        MusicPreference.objects.create(
            user=self.user,
            favorite_artists=["Vetusta Morla", "Txarango"],
            favorite_songs=["Copenhague", "Musica"],
        )
        mocked_search.return_value = {
            "type": "artist",
            "name": "Vetusta Morla",
            "spotify_url": "https://open.spotify.com/artist/example",
        }

        response = self.client.get(f"/api/users/{self.user.id}/spotify/artist/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Vetusta Morla")

    def test_spotify_endpoint_requires_credentials(self):
        MusicPreference.objects.create(
            user=self.user,
            favorite_artists=["Vetusta Morla"],
            favorite_songs=["Copenhague"],
        )

        with self.settings(SPOTIFY_CLIENT_ID="", SPOTIFY_CLIENT_SECRET=""):
            response = self.client.get(f"/api/users/{self.user.id}/spotify/artist/")

        self.assertEqual(response.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)

    @patch("music.views.SpotifyClient.search")
    def test_lookup_song_on_spotify_by_index(self, mocked_search):
        MusicPreference.objects.create(
            user=self.user,
            favorite_artists=["Vetusta Morla", "Juan Luis Guerra"],
            favorite_songs=["Copenhague", "La Bilirrubina"],
        )
        mocked_search.return_value = {
            "type": "track",
            "name": "La Bilirrubina",
            "spotify_url": "https://open.spotify.com/track/example",
        }

        response = self.client.get(f"/api/users/{self.user.id}/spotify/song/?index=1")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "La Bilirrubina")
