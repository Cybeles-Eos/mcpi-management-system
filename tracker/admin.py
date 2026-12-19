from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from unfold.admin import ModelAdmin
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from .models import Comment, Project, Task, TaskHistory, User


@admin.register(User)
class TrackerUserAdmin(UserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm
    fieldsets = UserAdmin.fieldsets + (("Role", {"fields": ("role",)}),)
    list_display = ("username", "email", "role", "is_staff")


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = ("project_name", "created_by", "created_at")
    search_fields = ("project_name",)


@admin.register(Task)
class TaskAdmin(ModelAdmin):
    list_display = ("title", "project", "status", "priority", "assigned_to", "due_date")
    list_filter = ("status", "priority", "project")
    search_fields = ("title", "description")


@admin.register(Comment)
class CommentAdmin(ModelAdmin):
    list_display = ("task", "user", "created_at")


@admin.register(TaskHistory)
class TaskHistoryAdmin(ModelAdmin):
    list_display = ("task", "changed_by", "old_status", "new_status", "changed_at")
    list_filter = ("new_status",)