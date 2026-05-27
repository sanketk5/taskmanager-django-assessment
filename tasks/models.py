import uuid

from django.contrib.auth.models import User
from django.db import models


class Task(models.Model):

    class Status(models.TextChoices):

        TODO = "TODO"
        IN_PROGRESS = "IN_PROGRESS"
        DONE = "DONE"

    class Priority(models.TextChoices):

        LOW = "LOW"
        MEDIUM = "MEDIUM"
        HIGH = "HIGH"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    title = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.TODO, db_index=True
    )

    priority = models.CharField(
        max_length=20, choices=Priority.choices, default=Priority.MEDIUM
    )

    due_date = models.DateField(blank=True, null=True, db_index=True)

    assigned_to = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="tasks"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def mark_complete(self):

        self.status = self.Status.DONE

        self.save(update_fields=["status"])
