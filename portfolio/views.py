from django.shortcuts import render, get_object_or_404
from .models import Project

# Create your views here.
def home(request):
    projects = Project.objects.all()

    return render(request, 'portfolio/home.html', {
        'projects': projects
    })

def about(request):
    return render(request, 'portfolio/about.html')

def projects(request):
    projects = Project.objects.all()

    return render(request, 'portfolio/projects.html', {
        'projects': projects
    })

def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    return render(request, 'portfolio/project_detail.html', {
        'project': project
    })

def skills(request):
    return render(request, 'portfolio/skills.html')

def resume(request):
    return render(request, 'portfolio/resume.html')

def contact(request):
    return render(request, 'portfolio/contact.html')