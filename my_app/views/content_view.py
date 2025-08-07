from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from django.contrib.auth.models import User
from my_app.models.category_model import Category
from my_app.models.product_model import Product
from my_app.models.varient_model import Varient 




@login_required(login_url='login')
def content(request):
    context = {
        'product_count': Product.objects.count(),
        'varient_count': Varient.objects.count(),
        'category_count': Category.objects.count(),
        'user_count': User.objects.count(),
        'recent_products': Product.objects.values('id', 'name', 'price', 'quantity', 'unit__name', 'category__name').order_by('-id')[:5],
        'recent_variants': Varient.objects.values('id', 'price', 'quantity', 'unit__name', 'product__name').order_by('-id')[:5],
        'recent_users': User.objects.values('username', 'date_joined').order_by('-date_joined')[:5],
    }
    return render(request, "pages/content.html", context)
  



