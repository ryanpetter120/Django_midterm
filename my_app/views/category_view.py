from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from my_app.models.category_model import Category
from my_app.forms import CategoryForm

def index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'created_at')  # default sort field
    direction = request.GET.get('dir', 'desc')    # default direction

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction to avoid SQL injection risks
    valid_sort_fields = ['name', 'description', 'created_at', 'is_active']
    if sort not in valid_sort_fields:
        sort = 'created_at'

    if direction not in ['asc', 'desc']:
        direction = 'desc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    categories_list = Category.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(categories_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/category/index.html', context)

def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_index')
    else:
        form = CategoryForm()
    return render(request, 'pages/category/form.html', {'form': form, 'action': 'Create'})

def edit_category(request, id):
    category = get_object_or_404(Category, pk=id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_index')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'pages/category/form.html', {'form': form, 'action': 'Edit'})

def delete_category(request, id):
    category = get_object_or_404(Category, pk=id)
    if request.method == 'POST':
        category.delete()
        return redirect('category_index')
    return render(request, 'pages/category/delete_form.html', {'category': category})