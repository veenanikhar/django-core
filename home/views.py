from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    return render(request, 'index.html')

def about(request):
    return HttpResponse("Hi, from Djnago server | about page")

def contact(request):
    return HttpResponse("Hi, from Djnago server | contact page")
