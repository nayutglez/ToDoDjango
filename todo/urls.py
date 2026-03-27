from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('tarea/<int:pk>/', views.todo_detail, name='todo_detail'),
    path('productos/<str:categoria>/', views.todo_list, name='tareas_por_categoria'),
]