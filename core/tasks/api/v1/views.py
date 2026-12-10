from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from ...models import Task
from core.tasks.api.v1.serializers import TaskSerializer
from django.shortcuts import get_object_or_404


class TaskListCreateAPIView(APIView):
    """
    API endpoint for listing and creating tasks.

    Authenticated users can view their own tasks
    and create new tasks.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Retrieve all tasks belonging to the current user.
        """
        queryset = Task.objects.filter(user=request.user)
        serializer = TaskSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(self, request):
        """
        Create a new task for the current user.
        """
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)




class TaskDetailAPIView(APIView):
    """
    API endpoint for retrieving, updating, and deleting tasks.

    Users can only access and modify their own tasks.
    """
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Retrieve a task owned by the current user.
        """
        task = get_object_or_404(Task,
                                 pk=pk,
                                 user=self.request.user
                                 )
        return task

    def get(self, request, pk):
        """
        Retrieve a specific task by its ID.
        """
        task = self.get_object(pk)
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    def put(self, request, pk):
        """
        Completely update an existing task.
        """
        task = self.get_object(pk)
        serializer = TaskSerializer(task, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        """
        Partially update an existing task.
        """
        task = self.get_object(pk)
        serializer = TaskSerializer(task,
                                    data=request.data,
                                    partial=True
                                    )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        """
        Delete a specific task.
        """
        task = self.get_object(pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
