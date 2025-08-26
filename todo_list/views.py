from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from.models import Task
from.forms import TaskForm
from.serializers import TaskSerializer
from.tasks import send_task_created_email

# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

#Task Crud:

def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request,  "task_list.html",  {"tasks": tasks})


def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            send_task_created_email.delay(task.title)
            return redirect ("task_list")
    else:
        form = TaskForm()
    return render(request, "add_task.html",  {"form": form})

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request, "update_task.html", {"form": form})


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request, "delete_task.html",  {"task": task})


