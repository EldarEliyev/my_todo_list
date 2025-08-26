from django.urls import path
from .views import task_list, add_task, update_task, delete_task

urlpatterns = [
    path('task_list/', task_list, name='task_list'),
    path('add_task/', add_task, name='add_task'),
    path('update_task/<int:pk>/', update_task, name='update_task'),
    path('delete_task/<int:pk>/', delete_task, name='delete_task'),
]
