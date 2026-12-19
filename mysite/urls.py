"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from tracker.views import board, move_task, new_task, task_detail, edit_task, task_modal

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
    path("board/", board, name="board"),
    path("tasks/<int:task_id>/", task_detail, name="task_detail"),
    path("tasks/<int:task_id>/move/", move_task, name="move_task"),
    path("tasks/new/", new_task, name="new_task"),
    path("tasks/<int:task_id>/modal/", task_modal, name="task_modal"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("tasks/<int:task_id>/edit/", edit_task, name="edit_task"),
]