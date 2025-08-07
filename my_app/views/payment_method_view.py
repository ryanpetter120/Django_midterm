from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from my_app.models.payment_method_model import PaymentMethod
from my_app.forms import PaymentMethodForm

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
    valid_sort_fields = ['id', 'name']
    if sort not in valid_sort_fields:
        sort = 'name'

    if direction not in ['asc', 'desc']:
        direction = 'asc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    payment_methods_list = PaymentMethod.objects.filter(
        Q(name__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(payment_methods_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'payment_methods': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/payment_method/index.html', context)

def create_payment_method(request):
    if request.method == 'POST':
        form = PaymentMethodForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('payment_method_index')
    else:
        form = PaymentMethodForm()
    return render(request, 'pages/payment_method/form.html', {'form': form, 'action': 'Create'})

def edit_payment_method(request, id):
    payment_method = get_object_or_404(PaymentMethod, pk=id)
    if request.method == 'POST':
        form = PaymentMethodForm(request.POST, instance=payment_method)
        if form.is_valid():
            form.save()
            return redirect('payment_method_index')
    else:
        form = PaymentMethodForm(instance=payment_method)
    return render(request, 'pages/payment_method/form.html', {'form': form, 'action': 'Update'})

def delete_payment_method(request, id):
    payment_method = get_object_or_404(PaymentMethod, pk=id)
    if request.method == 'POST':
        payment_method.delete()
        return redirect('payment_method_index')
    return render(request, 'pages/payment_method/delete_form.html', {'payment_method': payment_method})