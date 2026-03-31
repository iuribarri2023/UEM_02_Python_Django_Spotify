from rest_framework import generics
from drf_spectacular.utils import OpenApiExample, extend_schema

from .models import User
from .serializer import UserSerializer


class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @extend_schema(
        examples=[
            OpenApiExample(
                "CreateUser",
                value={
                    "username": "mateo",
                    "email": "mateo_mail@example.com",
                },
                request_only=True,
            )
        ]
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class UserRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @extend_schema(
        examples=[
            OpenApiExample(
                "UpdateUser",
                value={
                    "username": "sofia",
                    "email": "sofia_mail@example.com",
                },
                request_only=True,
            )
        ]
    )
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)
