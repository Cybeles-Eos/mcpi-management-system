from django import forms

from .models import Comment, Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["project", "title", "description", "priority", "assigned_to", "due_date"]
        widgets = {"due_date": forms.DateInput(attrs={"type": "date"})}

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["comment"]