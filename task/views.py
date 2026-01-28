from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .serializers import RegisterSerializer
from rest_framework import status
from rest_framework.permissions import AllowAny


from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.permissions import IsAuthenticated
from .serializers import TaskSerializer
from .models import Task
from .pagination import TaskPagination
# Create your views here.


@api_view(["POST"])
@permission_classes([AllowAny])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(
        {"message": "User registered successfully"},
        status=status.HTTP_201_CREATED
    )




class TaskListCreateView(ListCreateAPIView):
    """
    GET  /api/tasks/  -> List logged-in user's tasks
    POST /api/tasks/  -> Create new task
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = TaskPagination

    def get_queryset(self):
        # return only tasks created by logged-in user
        
        queryset = Task.objects.filter(created_by=self.request.user)

        status = self.request.query_params.get("status")
        if status:
            queryset = queryset.filter(status=status)

        return queryset.order_by("-created_at")

    def perform_create(self, serializer):
        # set logged-in user as creator
        serializer.save(created_by=self.request.user)


class TaskDetailView(RetrieveUpdateDestroyAPIView):
    """
    GET    /api/tasks/<id>/ -> Retrieve task
    PUT    /api/tasks/<id>/ -> Update task
    DELETE /api/tasks/<id>/ -> Delete task
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # user can only access their own tasks
        return Task.objects.filter(created_by=self.request.user)