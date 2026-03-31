import requests
from django.conf import settings


class SpotifyConfigurationError(Exception):
    pass


class SpotifyServiceError(Exception):
    pass


class SpotifyLookupError(Exception):
    pass


class SpotifyClient:
    token_url = "https://accounts.spotify.com/api/token"
    search_url = "https://api.spotify.com/v1/search"

    def __init__(self):
        self.client_id = settings.SPOTIFY_CLIENT_ID
        self.client_secret = settings.SPOTIFY_CLIENT_SECRET

    def search(self, query, search_type):
        if not self.client_id or not self.client_secret:
            raise SpotifyConfigurationError(
                "Spotify credentials are missing. Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET."
            )

        access_token = self._get_access_token()
        response = requests.get(
            self.search_url,
            headers={"Authorization": f"Bearer {access_token}"},
            params={"q": query, "type": search_type, "limit": 1},
            timeout=15,
        )

        try:
            response.raise_for_status()
        except requests.RequestException as exc:
            raise SpotifyServiceError("Spotify search request failed.") from exc

        payload = response.json()
        root_key = "artists" if search_type == "artist" else "tracks"
        items = payload.get(root_key, {}).get("items", [])

        if not items:
            raise SpotifyLookupError(f"No Spotify results were found for '{query}'.")

        first_item = items[0]
        return self._serialize_result(first_item, search_type)

    def _get_access_token(self):
        response = requests.post(
            self.token_url,
            data={"grant_type": "client_credentials"},
            auth=(self.client_id, self.client_secret),
            timeout=15,
        )

        try:
            response.raise_for_status()
        except requests.RequestException as exc:
            raise SpotifyServiceError("Could not authenticate against Spotify.") from exc

        access_token = response.json().get("access_token")
        if not access_token:
            raise SpotifyServiceError("Spotify did not return an access token.")
        return access_token

    def _serialize_result(self, item, search_type):
        if search_type == "artist":
            return {
                "type": "artist",
                "name": item.get("name"),
                "genres": item.get("genres", []),
                "followers": item.get("followers", {}).get("total"),
                "popularity": item.get("popularity"),
                "spotify_url": item.get("external_urls", {}).get("spotify"),
            }

        return {
            "type": "track",
            "name": item.get("name"),
            "album": item.get("album", {}).get("name"),
            "artists": [artist.get("name") for artist in item.get("artists", [])],
            "preview_url": item.get("preview_url"),
            "popularity": item.get("popularity"),
            "spotify_url": item.get("external_urls", {}).get("spotify"),
        }
