from django.shortcuts import render
from .models import tasks

# Create your views here.
def index(request):
    
    return render(request,'tasks/tasks.html')