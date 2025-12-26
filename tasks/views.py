from django.shortcuts import render
from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet для выполнения операций CRUD с задачами.
    """
    queryset = Task.objects.all().order_by('-created_at')  # Сортировка по новым
    serializer_class = TaskSerializer
