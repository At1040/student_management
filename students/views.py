from django.shortcuts import render
from .models import students
from django.http import HttpResponse
from .models import students
from django.urls import reverse

# Create your views here.

def index(request):
    return render(request, "students/index.html", {"students": students.objects.all()})


def view_student(request, id):
    student = student.objects.get(pk =id)
    return HttpResponse(request, "index")