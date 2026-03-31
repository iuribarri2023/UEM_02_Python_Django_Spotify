from django.http import JsonResponse


def api_home(request):
    return JsonResponse(
        {
            "message": "Django music preferences API is running.",
            "available_endpoints": {
                "users": "/api/users/",
                "user_detail": "/api/users/<id>/",
                "preferences": "/api/users/<id>/preferences/",
                "spotify_artist": "/api/users/<id>/spotify/artist/",
                "spotify_song": "/api/users/<id>/spotify/song/",
            },
            "compatibility_endpoints": {
                "users_legacy": "/api-users/users/",
                "preferences_legacy": "/api-music/users/<id>/preferences/",
            },
        }
    )
