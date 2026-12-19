from django.shortcuts import render
from django.http import HttpResponse
#from django.db import models
#from .models import Student

# Create your models here.
def home(request):
    students = [
        {
            'id': 1,
            'name': 'Zach',
            'age': 21,
            'email': 'zach@gmail.com'
        },
        {
            'id': 2,
            'name': 'John',
            'age': 22,
            'email': 'john@gmail.com'
        },
        {
            'id': 3,
            'name': 'Sarah',
            'age': 20,
            'email': 'sarah@gmail.com'
        },
        {
            'id': 4,
            'name': 'Michael',
            'age': 23,
            'email': 'michael@gmail.com'
        },
        {
            'id': 5,
            'name': 'Ashley',
            'age': 19,
            'email': 'ashley@gmail.com'
        }
    ]

    return render(request, 'polls/home.html', {
        'students': students
    })

# Create your views here.
# def index(request):
#     return HttpResponse("Hello, world. You're at the polls index.")

