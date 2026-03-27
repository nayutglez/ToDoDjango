from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo


def todo_list(request, categoria=None):
    if categoria==None:
        todos = Todo.objects.all()
    elif categoria=="True":
        todos= Todo.objects.filter(pending=True)
    else:
        todos= Todo.objects.filter(pending=False)

    if request.method == "POST":
        if "pendiente" in request.POST:
            todos =Todo.objects.filter(pending=True)
            return redirect("todo_list")
        
        # Add Task
        if "add_task" in request.POST:
            title = request.POST.get("title")
            if title:
                Todo.objects.create(title=title)
            return redirect("todo_list")

        # Edit Task
        if "edit_task" in request.POST:
            task_id = request.POST.get("task_id")
            new_title = request.POST.get("new_title")
            todo = get_object_or_404(Todo, id=task_id)
            todo.title = new_title
            todo.save()
            return redirect("todo_list")

        # Delete Task
        if "delete_task" in request.POST:
            task_id = request.POST.get("task_id")
            todo = get_object_or_404(Todo, id=task_id)
            todo.delete()
            return redirect("todo_list")
        
        if "changeP" in request.POST:
            task_id = request.POST.get("task_id")
            task = get_object_or_404(Todo, id=task_id)
            task.pending= not task.pending
            task.save()
            return redirect("todo_list")

        # Clear All
        if "clear_all" in request.POST:
            Todo.objects.all().delete()
            return redirect("todo_list")

    return render(request, "todo/list.html", {
        "todos": todos,
        "task_count": todos.count()
    })

def todo_detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        # Edit Task
        if "edit_task" in request.POST:
            task_id = request.POST.get("task_id")
            new_title = request.POST.get("new_title")
            todo = get_object_or_404(Todo, id=task_id)
            todo.title = new_title
            todo.save()
            return redirect("todo_list"
            "")

        # Delete Task
        if "delete_task" in request.POST:
            task_id = request.POST.get("task_id")
            todo = get_object_or_404(Todo, id=task_id)
            todo.delete()
            return redirect("todo_list")
        
        if "changeP" in request.POST:
            task_id = request.POST.get("task_id")
            task = get_object_or_404(Todo, id=task_id)
            task.pending= not task.pending
            task.save()
            return redirect("todo_list")

    return render(request, 'todo/todo_detail.html', {'todo': todo})

def lista_productos(request):
    # Obtener el parámetro 'categoria' de la URL, por defecto None
    categoria = request.GET.get('categoria')
    
    if categoria:
        # Filtrar si existe la categoría
        productos = Producto.objects.filter(categoria=categoria)
    else:
        # Mostrar todos si no hay filtro
        productos = Producto.objects.all()
    
    return render(request, 'productos.html', {'productos': productos})