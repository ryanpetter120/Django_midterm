from django.shortcuts import render, redirect, get_object_or_404
from my_app.models.staff_model import Staff
from my_app.models.position_model import Position
from my_app.forms import StaffForm

def index(request):
    staffs = Staff.objects.all()
    return render(request, 'pages/staff/index.html', {'staffs': staffs})

def create_staff(request):
    form = StaffForm(request.POST or None)
    positions = Position.objects.all()
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('staff_index')
    return render(request, 'pages/staff/form.html', {'form': form, 'action': 'Create', 'positions': positions})

def edit_staff(request, id):
    staff = get_object_or_404(Staff, pk=id)
    form = StaffForm(request.POST or None, instance=staff)
    positions = Position.objects.all()
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('staff_index')
    return render(request, 'pages/staff/form.html', {'form': form, 'action': 'Edit', 'positions': positions})

def delete_staff(request, id):
    staff = get_object_or_404(Staff, pk=id)
    if request.method == 'POST':
        staff.delete()
        return redirect('staff_index')
    return render(request, 'pages/staff/delete_form.html', {'staff': staff})
