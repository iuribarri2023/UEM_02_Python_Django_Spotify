from rest_framework import serializers
from drf_spectacular.utils import OpenApiExample, extend_schema_serializer

from .models import MusicPreference


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "PreferenceResponse",
            summary="Stored music preference",
            value={
                "id": 1,
                "user": 1,
                "favorite_artists": ["Vetusta Morla", "Els Amics de les Arts"],
                "favorite_songs": ["Copenhague", "Jean-Luc"],
            },
            response_only=True,
        ),
        OpenApiExample(
            "PreferenceRequest",
            summary="Create or update preference",
            value={
                "favorite_artists": ["Txarango", "Juan Luis Guerra"],
                "favorite_songs": ["Benvinguts", "La Bilirrubina"],
            },
            request_only=True,
        ),
    ]
)
class MusicPreferenceSerializer(serializers.ModelSerializer):
    favorite_artists = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        allow_empty=True,
    )
    favorite_songs = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        allow_empty=True,
    )

    class Meta:
        model = MusicPreference
        fields = ["id", "user", "favorite_artists", "favorite_songs"]
        read_only_fields = ["id", "user"]

    def validate_favorite_artists(self, value):
        return [item.strip() for item in value if item.strip()]

    def validate_favorite_songs(self, value):
        return [item.strip() for item in value if item.strip()]

    def validate(self, attrs):
        artists = attrs.get(
            "favorite_artists",
            getattr(self.instance, "favorite_artists", []),
        )
        songs = attrs.get(
            "favorite_songs",
            getattr(self.instance, "favorite_songs", []),
        )

        if not artists and not songs:
            raise serializers.ValidationError(
                "At least one musical preference must be provided."
            )

        return attrs


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "SpotifyArtistResponse",
            value={
                "type": "artist",
                "name": "Vetusta Morla",
                "genres": ["indie espanol", "pop rock"],
                "followers": 350000,
                "popularity": 67,
                "spotify_url": "https://open.spotify.com/artist/example",
            }
        )
    ]
)
class SpotifyArtistResultSerializer(serializers.Serializer):
    type = serializers.CharField()
    name = serializers.CharField()
    genres = serializers.ListField(child=serializers.CharField(), required=False)
    followers = serializers.IntegerField(required=False, allow_null=True)
    popularity = serializers.IntegerField(required=False, allow_null=True)
    spotify_url = serializers.URLField(required=False, allow_null=True)


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "SpotifySongResponse",
            value={
                "type": "track",
                "name": "Copenhague",
                "album": "Un dia en el mundo",
                "artists": ["Vetusta Morla"],
                "preview_url": "https://p.scdn.co/mp3-preview/example",
                "popularity": 61,
                "spotify_url": "https://open.spotify.com/track/example",
            }
        )
    ]
)
class SpotifySongResultSerializer(serializers.Serializer):
    type = serializers.CharField()
    name = serializers.CharField()
    album = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    artists = serializers.ListField(child=serializers.CharField(), required=False)
    preview_url = serializers.URLField(required=False, allow_null=True)
    popularity = serializers.IntegerField(required=False, allow_null=True)
    spotify_url = serializers.URLField(required=False, allow_null=True)
