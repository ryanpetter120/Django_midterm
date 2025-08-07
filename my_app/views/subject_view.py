from django.shortcuts import render, redirect, get_object_or_404
from my_app.models.subject_model import Subject
from my_app.forms import SubjectForm

def index(request):
    subjects = Subject.objects.all()
    return render(request, 'pages/subject/index.html', {'subjects': subjects})


def create_subject(request):
    form = SubjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        subject = form.save(commit=False)
        subject.created_by = "Admin" 
        subject.updated_by = "Admin"
        subject.save()
        return redirect('subject_index')
    return render(request, 'pages/subject/form.html', {'form': form, 'action': 'Create'})


def edit_subject(request, id):
    subject = get_object_or_404(Subject, pk=id)
    form = SubjectForm(request.POST or None, instance=subject)
    if request.method == 'POST' and form.is_valid():
        subject = form.save(commit=False)
        subject.updated_by = "Admin"
        subject.save()
        return redirect('subject_index')
    return render(request, 'pages/subject/form.html', {'form': form, 'action': 'Edit'})


def delete_subject(request, id):
    subject = get_object_or_404(Subject, pk=id)
    if request.method == 'POST':
        subject.delete()
        return redirect('subject_index')
    return render(request, 'pages/subject/delete_form.html', {'subject': subject})


