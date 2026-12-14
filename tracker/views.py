from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST

from .models import Task, TaskHistory


@login_required(login_url="/admin/login/")
def board(request):
    tasks = Task.objects.select_related("project", "assigned_to")
    columns = [
        (label, [t for t in tasks if t.status == value])
        for value, label in Task.STATUSES
    ]
    return render(request, "tracker/board.html", {"columns": columns})


@require_POST
@login_required(login_url="/admin/login/")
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