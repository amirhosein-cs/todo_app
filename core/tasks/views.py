from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Task


# Create your views here.


class TaskList(LoginRequiredMixin, ListView):
    model = Task

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(user=self.request.user)
        return queryset


class TaskCreate(LoginRequiredMixin, CreateView):
    model = Task
    fields = ("title", "description")
    success_url = '/tasks/'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdate(LoginRequiredMixin, UpdateView):
    model = Task
    fields = ("title", "description")
    success_url = '/tasks/'

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskDelete(LoginRequiredMixin, DeleteView):
    model = Task
    success_url = '/tasks/'

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskComplete(LoginRequiredMixin, View):

    def post(self, request, pk):
        task = get_object_or_404(
            Task,
            pk=pk,
            user=request.user
        )
        task.completed = not task.completed
        task.save()
        return redirect('tasks')
