from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
from rest_framework.filters import OrderingFilter

from .models import Task
from .permissions import IsOwner
from .serializers import TaskSerializer
from .services import TaskService


class TaskViewSet(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    queryset = Task.objects.all().order_by("-created_at")

    permission_classes = [IsAuthenticated, IsOwner]

    filter_backends = [DjangoFilterBackend, OrderingFilter]

    filterset_fields = ["status", "priority", "assigned_to"]

    ordering_fields = ["created_at", "due_date", "priority"]

    def get_queryset(self):

        return Task.objects.all().select_related("assigned_to")

    def perform_create(self, serializer):
        serializer.save(assigned_to=self.request.user)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):

        task = self.get_object()

        TaskService.complete(task)

        return Response({"message": "completed"}, status=status.HTTP_200_OK)

    def get_permissions(self):

        if self.action in [
            "retrieve",
            "update",
            "partial_update",
            "destroy",
            "complete",
        ]:
            return [IsAuthenticated(), IsOwner()]

        return [IsAuthenticated()]
