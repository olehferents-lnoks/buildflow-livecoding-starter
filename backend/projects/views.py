from rest_framework import viewsets

from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class TaskViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        queryset = Task.objects.select_related("project").all()

        status = self.request.query_params.get("status")
        if status:
            queryset = queryset.filter(status=status)

        project = self.request.query_params.get("project")
        if project:
            queryset = queryset.filter(project_id=project)

        return queryset
