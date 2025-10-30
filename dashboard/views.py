from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def dashboard(request):
    return HttpResponse("<h2>Welcome to the Django POS Dashboard</h2>")