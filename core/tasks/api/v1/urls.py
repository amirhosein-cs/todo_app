from django.urls import path, include
from .views import TaskListCreateAPIView, TaskDetailAPIView

app_name = "api_v1"

urlpatterns = [
    # List all tasks and create a new task.
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list'),
    # Retrieve, update, or delete a specific task.
    path('tasks/<int:pk>/', TaskDetailAPIView.as_view(), name='task-detail')
]