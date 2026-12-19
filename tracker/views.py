from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone

from .forms import CommentForm, TaskForm
from .models import Project, Task, TaskHistory


@login_required
def board(request):
    tasks = Task.objects.select_related("project", "assigned_to")

    project_id = request.GET.get("project", "")
    mine = request.GET.get("mine")
    if project_id.isdecimal():
        tasks = tasks.filter(project_id=project_id)
    if mine:
        tasks = tasks.filter(assigned_to=request.user)

    columns = [
        (label, [t for t in tasks if t.status == value])
        for value, label in Task.STATUSES
    ]
    return render(request, "tracker/board.html", {
        "columns": columns,
        "projects": Project.objects.all(),
        "project_id": project_id,
        "mine": mine,
        "today": timezone.localdate(),
        "task_form": TaskForm(),
    })

@require_POST
@login_required
def move_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    status = request.POST.get("status")
    if status not in dict(Task.STATUSES):
        return HttpResponseBadRequest("Invalid status")
    if status != task.status:
        TaskHistory.objects.create(task=task, changed_by=request.user,
                                   old_status=task.status, new_status=status)
        task.status = status
        task.save()
    return HttpResponse(status=204)


@login_required
def new_task(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        task = form.save(commit=False)
        task.created_by = request.user
        task.save()
        return redirect("board")
    return render(request, "tracker/new_task.html", {"form": form})


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = CommentForm(request.POST or None)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.task = task
        comment.user = request.user
        comment.save()
        return redirect("task_detail", task_id=task.id)
    return render(request, "tracker/task_detail.html", {
        "task": task,
        "form": form,
        "comments": task.comment_set.select_related("user").order_by("created_at"),
        "history": task.taskhistory_set.select_related("changed_by").order_by("-changed_at"),
    })

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = TaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect("task_detail", task_id=task.id)
    return render(request, "tracker/new_task.html", {"form": form, "task": task})

@login_required
def task_modal(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = CommentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        comment = form.save(commit=False)
        comment.task = task
        comment.user = request.user
        comment.save()
        form = CommentForm()
    return render(request, "tracker/_task_modal.html", {
        "task": task,
        "form": form,
        "comments": task.comment_set.select_related("user").order_by("created_at"),
        "history": task.taskhistory_set.select_related("changed_by").order_by("-changed_at"),
    })