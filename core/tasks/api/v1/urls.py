from django.urls import path, include
from .views import TaskListCreateAPIView, TaskDetailAPIView

app_name = "api_v1"

urlpatterns = [
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list'),
    path('tasks/<int:pk>/', TaskDetailAPIView.as_view(), name='task-detail')
]