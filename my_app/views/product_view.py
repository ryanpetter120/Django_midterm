from django.shortcuts import render, redirect, get_object_or_404
from my_app.models.product_model import Product
from my_app.forms import ProductForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import login_required



@login_required(login_url='login')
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
    valid_sort_fields = ['name', 'description', 'price', 'quantity', 'category__name', 'unit__name', 'created_at', 'is_active']
    if sort not in valid_sort_fields:
        sort = 'created_at'

    if direction not in ['asc', 'desc']:
        direction = 'desc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    products_list = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(category__name__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(products_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'products': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/product/index.html', context)

# rest of your views unchanged
def create_product(request):
    form = ProductForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('product_index')
    return render(request, 'pages/product/form.html', {'form': form, 'action': 'Create'})
 

def edit_product(request, id):
    product = get_object_or_404(Product, pk=id)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('product_index')
    return render(request, 'pages/product/form.html', {'form': form, 'action': 'Edit'})

def delete_product(request, id):
    product = get_object_or_404(Product, pk=id)
    if request.method == 'POST':
        product.delete()
        return redirect('product_index')
    return render(request, 'pages/product/delete_form.html', {'product': product})
