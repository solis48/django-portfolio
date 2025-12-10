from django.shortcuts import render
from django.http import HttpResponse
from .models import dataClass

# Create your views here.
def generate(request):
    getAllData = dataClass.objects.all()

    context = {
        'ShowData': getAllData
    }
    
    return render(request, 'index.html', context)