from rest_framework import status
from rest_framework.test import APITestCase

from .models import User


class UserApiTests(APITestCase):
    def test_create_user(self):
        response = self.client.post(
            "/api/users/",
            {"username": "marta", "email": "MARTA@example.com"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["email"], "marta@example.com")

    def test_update_user(self):
        user = User.objects.create(username="pablo", email="pablo@example.com")

        response = self.client.put(
            f"/api/users/{user.id}/",
            {"username": "pablo_new", "email": "pablo_new@example.com"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "pablo_new")
