from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "all")

    if query:
        tasks = tasks.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )

    if status == "done":
        tasks = tasks.filter(is_done=True)
    elif status == "open":
        tasks = tasks.filter(is_done=False)

    total_count = Task.objects.count()
    completed_count = Task.objects.filter(is_done=True).count()
    open_count = total_count - completed_count
    completion_percent = (
        round(completed_count / total_count * 100) if total_count else 0
    )

    return render(
        request,
        "tasks/task_list.html",
        {
            "tasks": tasks,
            "query": query,
            "status": status,
            "total_count": total_count,
            "completed_count": completed_count,
            "open_count": open_count,
            "completion_percent": completion_percent,
        },
    )


def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm()

    return render(request, "tasks/task_form.html", {"form": form})


@require_POST
def task_toggle(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.is_done = not task.is_done
    task.save(update_fields=["is_done"])
    return redirect("task_list")


@require_POST
def task_delete(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.delete()
    return redirect("task_list")
