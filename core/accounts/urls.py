from django.urls import path
from django.contrib.auth.views import LogoutView, LoginView
from .views import RegisterUser


urlpatterns = [
    path('login/', LoginView.as_view(next_page='/tasks/'), name='login'),
    path('logout/', LogoutView.as_view(next_page='/accounts/login/'), name='logout'),
    path('register/',RegisterUser.as_view(),name='register'),
]
