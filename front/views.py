from django.shortcuts import render, HttpResponse
from django.contrib import admin
# Create your views here.

def login(request):
    return render(request, "home.html")
    #return HttpResponse("Login Page")

def universal(request):
    return HttpResponse("Universal Page")

