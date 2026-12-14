from django.urls import path
from .views import TaskList, TaskCreate, TaskUpdate, TaskDelete, TaskComplete

urlpatterns = [
    # Display the list of tasks.
    path('tasks/', TaskList.as_view(), name='tasks'),
    # Create a new task.
    path('CreateTask/',TaskCreate.as_view(),name='CreateTask'),
    # Update an existing task.
    path('updateTask/<int:pk>/',TaskUpdate.as_view(),name='updateTask'),
    # Delete an existing task.
    path('deleteTask/<int:pk>/',TaskDelete.as_view(),name='deleteTask'),
    # Mark a task as completed.
    path('completeTask/<int:pk>/',TaskComplete.as_view(),name='completeTask'),
]