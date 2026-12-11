from django.shortcuts import render
from django.http import HttpResponse
from django.db import models
from .models import Student

# Create your models here.
def home(request):
    students = {1,'zach','male'}

    return render(request, 'polls/home.html', {
        'students': students
    })

# Create your views here.
def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")

