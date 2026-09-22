from django.urls import path
from .views import TaskList, TaskCreate, TaskUpdate, TaskDelete, TaskComplete

urlpatterns = [
    path('tasks/', TaskList.as_view(), name='tasks'),
    path('CreateTask/',TaskCreate.as_view(),name='CreateTask'),
    path('updateTask/<int:pk>/',TaskUpdate.as_view(),name='updateTask'),
    path('deleteTask/<int:pk>/',TaskDelete.as_view(),name='deleteTask'),
    path('completeTask/<int:pk>/',TaskComplete.as_view(),name='completeTask'),
]