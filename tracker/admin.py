from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Project, Task, Comment, TaskHistory

@admin.register(User)
class TrackerUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Role", {"fields": ("role",)}),)

admin.site.register([Project, Task, Comment, TaskHistory])