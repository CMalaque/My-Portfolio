from django.shortcuts import render
from .models import About, Resume

def home(request):
    about = About.objects.first()
    resume = Resume.objects.first()
    return render(request, "portfolio/home.html", {"about": about, "resume": resume})
