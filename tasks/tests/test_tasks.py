from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken
from tasks.models import Task


class TaskTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(username="u1", password="pass123")

        token = RefreshToken.for_user(self.user)

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token.access_token}")

    def test_create_task(self):
        response = self.client.post("/api/tasks/", {"title": "abc"})

        self.assertEqual(response.status_code, 201)

    def test_filter(self):

        Task.objects.create(title="t", status="DONE", assigned_to=self.user)

        response = self.client.get("/api/tasks/?status=DONE")

        self.assertEqual(response.status_code, 200)

    def test_complete(self):

        task = Task.objects.create(title="x", assigned_to=self.user)

        response = self.client.post(f"/api/tasks/{task.id}/complete/")

        self.assertEqual(response.status_code, 200)

    def test_unauthenticated(self):

        self.client.credentials()

        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, 401)

    def test_cross_user(self):

        u2 = User.objects.create_user(username="x")

        task = Task.objects.create(title="t", assigned_to=u2)

        response = self.client.delete(f"/api/tasks/{task.id}/")

        self.assertEqual(response.status_code, 403)
