from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return render(request,'SUB/dashboard.html')
def about(request):
    return HttpResponse("a propos de nous")

# Create your views here.
