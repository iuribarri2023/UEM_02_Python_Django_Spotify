from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from users.models import User

from .models import MusicPreference
from .serializer import (
    MusicPreferenceSerializer,
    SpotifyArtistResultSerializer,
    SpotifySongResultSerializer,
)
from .services.spotify import (
    SpotifyClient,
    SpotifyConfigurationError,
    SpotifyLookupError,
    SpotifyServiceError,
)


class MusicPreferenceDetailView(GenericAPIView):
    serializer_class = MusicPreferenceSerializer

    def _get_user(self, user_id):
        return get_object_or_404(User, pk=user_id)

    def _get_preference(self, user):
        return get_object_or_404(MusicPreference, user=user)

    @extend_schema(responses=MusicPreferenceSerializer)
    def get(self, request, user_id):
        user = self._get_user(user_id)
        preference = self._get_preference(user)
        serializer = MusicPreferenceSerializer(preference)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(request=MusicPreferenceSerializer, responses=MusicPreferenceSerializer)
    def post(self, request, user_id):
        user = self._get_user(user_id)

        if MusicPreference.objects.filter(user=user).exists():
            return Response(
                {"detail": "This user already has saved musical preferences."},
                status=status.HTTP_409_CONFLICT,
            )

        serializer = MusicPreferenceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @extend_schema(request=MusicPreferenceSerializer, responses=MusicPreferenceSerializer)
    def put(self, request, user_id):
        user = self._get_user(user_id)
        preference = self._get_preference(user)
        serializer = MusicPreferenceSerializer(preference, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(request=MusicPreferenceSerializer, responses=MusicPreferenceSerializer)
    def patch(self, request, user_id):
        user = self._get_user(user_id)
        preference = self._get_preference(user)
        serializer = MusicPreferenceSerializer(
            preference,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(responses={204: None})
    def delete(self, request, user_id):
        user = self._get_user(user_id)
        preference = self._get_preference(user)
        preference.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BaseSpotifyLookupView(GenericAPIView):
    preference_field = None
    spotify_search_type = None
    serializer_class = None

    def get_preference_values(self, preference):
        return getattr(preference, self.preference_field)

    def get_search_value(self, values, request):
        raw_index = request.query_params.get("index", "0")

        try:
            index = int(raw_index)
        except ValueError:
            raise ValueError("The query parameter 'index' must be an integer.")

        if index < 0:
            raise ValueError("The query parameter 'index' must be zero or positive.")

        if index >= len(values):
            raise ValueError(
                f"The query parameter 'index' is out of range for '{self.preference_field}'."
            )

        return values[index]

    def get(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        preference = get_object_or_404(MusicPreference, user=user)
        search_values = self.get_preference_values(preference)

        if not search_values:
            return Response(
                {"detail": f"The field '{self.preference_field}' is empty for this user."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            search_value = self.get_search_value(search_values, request)
        except ValueError as exc:
            return Response(
                {"detail": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        client = SpotifyClient()

        try:
            result = client.search(search_value, self.spotify_search_type)
        except SpotifyConfigurationError as exc:
            return Response(
                {"detail": str(exc)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except SpotifyLookupError as exc:
            return Response(
                {"detail": str(exc)},
                status=status.HTTP_404_NOT_FOUND,
            )
        except SpotifyServiceError as exc:
            return Response(
                {"detail": str(exc)},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        return Response(result, status=status.HTTP_200_OK)


class FavoriteArtistSpotifyView(BaseSpotifyLookupView):
    preference_field = "favorite_artists"
    spotify_search_type = "artist"
    serializer_class = SpotifyArtistResultSerializer

    @extend_schema(responses=SpotifyArtistResultSerializer)
    def get(self, request, user_id):
        return super().get(request, user_id)


class FavoriteSongSpotifyView(BaseSpotifyLookupView):
    preference_field = "favorite_songs"
    spotify_search_type = "track"
    serializer_class = SpotifySongResultSerializer

    @extend_schema(responses=SpotifySongResultSerializer)
    def get(self, request, user_id):
        return super().get(request, user_id)
