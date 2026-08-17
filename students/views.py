from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def home(request):
    return render(request, 'home.html')


def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        gender = request.POST['gender']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        course = request.POST['course']

        Student.objects.create(
            name=name,
            age=age,
            gender=gender,
            email=email,
            phone=phone,
            address=address,
            course=course
        )

        return redirect('student_list')

    return render(request, 'add_student.html')


def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.gender = request.POST['gender']
        student.email = request.POST['email']
        student.phone = request.POST['phone']
        student.address = request.POST['address']
        student.course = request.POST['course']

        student.save()

        return redirect('student_list')

    return render(request, 'edit_student.html', {'student': student})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()

    return redirect('student_list')