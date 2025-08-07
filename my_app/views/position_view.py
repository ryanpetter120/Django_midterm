
from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from my_app.models.position_model import Position
from my_app.forms import PositionForm

def index(request):
    positions = Position.objects.all()
    return render(request, 'pages/position/index.html', {'positions': positions})

def create_position(request):
    form = PositionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('position_index')
    return render(request, 'pages/position/form.html', {'form': form, 'action': 'Create'})

def edit_position(request, id):
    position = get_object_or_404(Position, pk=id)
    form = PositionForm(request.POST or None, instance=position)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('position_index')
    return render(request, 'pages/position/form.html', {'form': form, 'action': 'Edit'})

def update_position(request, pk):
    position = get_object_or_404(Position, pk=pk)
    if request.method == 'POST':
        form = PositionForm(request.POST, instance=position)
        if form.is_valid():
            form.save()
            return redirect('position_index')
    else:
        form = PositionForm(instance=position)
    return render(request, 'position/index.html', {'form': form, 'action': 'Update'})


def delete_position(request, id):
    position = get_object_or_404(Position, pk=id)
    if request.method == 'POST':
        position.delete()
        return redirect('position_index')
    return render(request, 'pages/position/delete_form.html', {'position': position})