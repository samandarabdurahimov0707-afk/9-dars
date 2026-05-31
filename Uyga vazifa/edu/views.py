from django.shortcuts import render
from .models import Course,Student

def index(request):
    courses=Course.objects.all()
    students=Student.objects.all()

    contex={
        'courses':courses,
        'students':students
    }

    return render(request, 'edu/index.html', contex)

def course_student(request, id):
    courses=Course.objects(id=id)
    students=courses.students.all()

    context={
        'courses':courses,
        'students':students,

    }

    return render(request,'all_students.html', context)


def detail(request, id):
    student=Student.objects.get(pk=id)
    return render(request, 'edu/detail.html',{'student':student})



