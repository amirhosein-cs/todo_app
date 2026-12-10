from ...models import Task
from rest_framework import serializers

class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        read_only_fields = ("id",)
        fields = ['id','title','description','completed']
