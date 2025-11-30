from django.shortcuts import render

from django.shortcuts import render
from .models import Task   # Importamos el modelo

def task_list(request):
    tasks = Task.objects.all()   # Trae todas las tareas de la BD
    return render(request, 'tasks/list.html', {'tasks': tasks})

