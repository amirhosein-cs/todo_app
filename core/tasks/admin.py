from django.contrib import admin

from .models import Task

# Register your models here.
class TaskListAdmin(admin.ModelAdmin):
    list_display = ("user","title")
    list_filter = ("user",)
admin.site.register(Task, TaskListAdmin)