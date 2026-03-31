from rest_framework import serializers
from drf_spectacular.utils import OpenApiExample, extend_schema_serializer

from .models import User


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "UserExample",
            summary="Example user",
            value={
                "id": 1,
                "username": "inigo",
                "email": "inigo_mail@example.com",
            },
            response_only=True,
        ),
        OpenApiExample(
            "CreateUserExample",
            summary="Create user payload",
            value={
                "username": "lucia",
                "email": "lucia_mail@example.com",
            },
            request_only=True,
        ),
    ]
)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]
        read_only_fields = ["id"]

    def validate_username(self, value):
        cleaned_value = value.strip()
        if not cleaned_value:
            raise serializers.ValidationError("Username cannot be empty.")
        return cleaned_value

    def validate_email(self, value):
        return value.strip().lower()
