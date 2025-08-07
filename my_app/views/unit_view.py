from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from my_app.models.unit_model import Unit
from my_app.forms import UnitForm

def index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'name')  # default sort field
    direction = request.GET.get('dir', 'asc')  # default direction

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction to avoid SQL injection risks
    valid_sort_fields = ['name']
    if sort not in valid_sort_fields:
        sort = 'name'

    if direction not in ['asc', 'desc']:
        direction = 'asc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    units_list = Unit.objects.filter(
        Q(name__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(units_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'units': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/unit/index.html', context)

def create_unit(request):
    if request.method == 'POST':
        form = UnitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('unit_index')
    else:
        form = UnitForm()
    return render(request, 'pages/unit/form.html', {'form': form, 'action': 'Create'})

def edit_unit(request, id):
    unit = get_object_or_404(Unit, id=id)
    if request.method == 'POST':
        form = UnitForm(request.POST, instance=unit)
        if form.is_valid():
            form.save()
            return redirect('unit_index')
    else:
        form = UnitForm(instance=unit)
    return render(request, 'pages/unit/form.html', {'form': form, 'action': 'Update'})

def delete_unit(request, id):
    unit = get_object_or_404(Unit, id=id)
    if request.method == 'POST':
        unit.delete()
        return redirect('unit_index')
    return render(request, 'pages/unit/delete_form.html', {'unit': unit})