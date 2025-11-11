from django.shortcuts import render
from  .models import Settings
# Create your views here.

def index(request):
    settings = Settings.objects.first()
    return render(request, 'index.html', {'settings' : settings})

def about(request):
    settings = Settings.objects.first()
    return render(request, 'about.html', {'settings' : settings})

def contact(request):
    settings = Settings.objects.first()
    return render(request, 'contact.html', {'settings' : settings})