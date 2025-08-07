from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from my_app.models.varient_model import Varient, Product, Unit
from my_app.forms import VarientForm


def index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'product__name')  # default sort field
    direction = request.GET.get('dir', 'asc')  # default direction

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction to avoid SQL injection risks
    valid_sort_fields = ['product__name', 'unit__name', 'price', 'quantity']
    if sort not in valid_sort_fields:
        sort = 'product__name'

    if direction not in ['asc', 'desc']:
        direction = 'asc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    varients_list = Varient.objects.filter(
        Q(product__name__icontains=query) |
        Q(unit__name__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(varients_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'varients': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/varient/index.html', context)

def create_varient(request):
    form = VarientForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('varient_index')
    return render(request, 'pages/varient/form.html', {'form': form, 'action': 'Add'})

def edit_varient(request, id):
    varient = get_object_or_404(Varient, id=id)
    form = VarientForm(request.POST or None, instance=varient)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('varient_index')
    return render(request, 'pages/varient/form.html', {'form': form, 'action': 'Edit'})

def delete_varient(request, id):
    varient = get_object_or_404(Varient, id=id)
    if request.method == 'POST':
        varient.delete()
        return redirect('varient_index')
    return render(request, 'pages/varient/delete_form.html', {'varient': varient})