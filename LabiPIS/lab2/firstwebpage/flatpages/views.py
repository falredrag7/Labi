from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render
from django import template

def home(request):
    return render(request, 'index.html')
# страница /hello/
def hello(request):
    return HttpResponse(u'Привет, Мир!')
