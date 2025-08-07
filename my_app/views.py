
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django import forms
from django.contrib import messages

from django.core.paginator import Paginator
from django.db.models import Q




class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=False)
    password_confirm = forms.CharField(widget=forms.PasswordInput, required=False, label="Confirm Password")

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'is_active']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")
        if password or password_confirm:
            if password != password_confirm:
                raise forms.ValidationError("Passwords do not match.")
        return cleaned_data




def user_index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'username')
    direction = request.GET.get('dir', 'asc')

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction
    valid_sort_fields = ['username', 'email', 'first_name', 'last_name']
    if sort not in valid_sort_fields:
        sort = 'username'
    if direction not in ['asc', 'desc']:
        direction = 'asc'

    # Build query
    users_list = User.objects.all()
    if query:
        users_list = users_list.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    # Sorting
    order_prefix = '' if direction == 'asc' else '-'
    users_list = users_list.order_by(f'{order_prefix}{sort}')

    # Pagination
    paginator = Paginator(users_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'users': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/user/index.html', context)


def user_create(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            if form.cleaned_data['password']:
                user.password = make_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'User created successfully.')
            return redirect('user_index')
    else:
        form = UserForm()
    return render(request, 'user/form.html', {'form': form, 'action': 'Create'})

def user_edit(request, id):
    user = get_object_or_404(User, id=id)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            if form.cleaned_data['password']:
                user.password = make_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'User updated successfully.')
            return redirect('user_index')
    else:
        form = UserForm(instance=user)
    return render(request, 'user/form.html', {'form': form, 'action': 'Edit'})

def user_delete(request, id):
    user = get_object_or_404(User, id=id)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('user_index')
    return render(request, 'user/delete_form.html', {'user': user})

# Create your views here.

def home(request):
    return render(request, "index.html")

def content(request):
    return render(request, "pages/content.html")



