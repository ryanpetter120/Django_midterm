from django.shortcuts import render, redirect, get_object_or_404
from my_app.models.teacher_model import Teacher
from my_app.models.subject_model import Subject
from my_app.forms import TeacherForm

import os
from django.conf import settings


def index(request):
    teachers = Teacher.objects.select_related('subject').all()
    return render(request, 'pages/teacher/index.html', {'teachers': teachers})


def create_teacher(request):
    form = TeacherForm(request.POST or None, request.FILES or None)
    subjects = Subject.objects.all()
    if request.method == 'POST':
        if form.is_valid():
            teacher = form.save(commit=False)
            teacher.created_by = "admin"       # ← Replace with request.user.username if using auth
            teacher.updated_by = "admin"
            teacher.save()
            return redirect('teacher_index')
    return render(request, 'pages/teacher/form.html', {
        'form': form,
        'action': 'Create',
        'subjects': subjects
    })


def edit_teacher(request, id):
    teacher = get_object_or_404(Teacher, pk=id)
    old_photo = teacher.photo.path if teacher.photo else None

    form = TeacherForm(request.POST or None, request.FILES or None, instance=teacher)
    if request.method == 'POST' and form.is_valid():
        if request.FILES.get('photo') and old_photo and os.path.exists(old_photo):
            os.remove(old_photo)  # delete old photo file

        teacher = form.save(commit=False)
        teacher.updated_by = "Admin"
        teacher.save()
        return redirect('teacher_index')
    return render(request, 'pages/teacher/form.html', {'form': form, 'action': 'Edit'})



def delete_teacher(request, id):
    teacher = get_object_or_404(Teacher, pk=id)
    if request.method == 'POST':
        if teacher.photo and os.path.exists(teacher.photo.path):
            os.remove(teacher.photo.path)  # delete photo file
        teacher.delete()
        return redirect('teacher_index')
    return render(request, 'pages/teacher/delete_form.html', {'teacher': teacher})
