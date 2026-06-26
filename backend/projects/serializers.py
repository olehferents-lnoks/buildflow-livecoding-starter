from django.utils import timezone
from rest_framework import serializers

from .models import Project, Task


class TaskSerializer(serializers.ModelSerializer):
    days_until_due = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "title",
            "assignee",
            "status",
            "due_date",
            "days_until_due",
            "created_at",
        ]

    def get_days_until_due(self, obj):
        if obj.due_date is None:
            return None
        return (obj.due_date - timezone.localdate()).days


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "name", "client_name", "created_at"]
