
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import Permission, User
from django.contrib.contenttypes.models import ContentType
from django import forms
from django.contrib import messages

from django.contrib.auth.hashers import make_password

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

class PermissionForm(forms.ModelForm):
    class Meta:
        model = Permission
        fields = ['name', 'codename', 'content_type']

    def clean_codename(self):
        codename = self.cleaned_data['codename']
        if not codename.islower() or ' ' in codename:
            raise forms.ValidationError("Codename must be lowercase and contain no spaces.")
        return codename

def permission_index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'name')
    direction = request.GET.get('dir', 'asc')

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction
    valid_sort_fields = ['name', 'codename']
    if sort not in valid_sort_fields:
        sort = 'name'
    if direction not in ['asc', 'desc']:
        direction = 'asc'

    # Build query
    permissions_list = Permission.objects.select_related('content_type')
    if query:
        permissions_list = permissions_list.filter(
            Q(name__icontains=query) | Q(codename__icontains=query)
        )

    # Sorting
    order_prefix = '' if direction == 'asc' else '-'
    permissions_list = permissions_list.order_by(f'{order_prefix}{sort}')

    # Pagination
    paginator = Paginator(permissions_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'permissions': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/permission/index.html', context)


def permission_create(request):
    if request.method == 'POST':
        form = PermissionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Permission created successfully.')
            return redirect('permission_index')
    else:
        form = PermissionForm()
    return render(request, 'pages/permission/form.html', {'form': form, 'action': 'Create'})

def permission_edit(request, id):
    permission = get_object_or_404(Permission, id=id)
    if request.method == 'POST':
        form = PermissionForm(request.POST, instance=permission)
        if form.is_valid():
            form.save()
            messages.success(request, 'Permission updated successfully.')
            return redirect('permission_index')
    else:
        form = PermissionForm(instance=permission)
    return render(request, 'pages/permission/form.html', {'form': form, 'action': 'Edit'})

def permission_delete(request, id):
    permission = get_object_or_404(Permission, id=id)
    if request.method == 'POST':
        permission.delete()
        messages.success(request, 'Permission deleted successfully.')
        return redirect('permission_index')
    return render(request, 'pages/permission/delete_form.html', {'permission': permission})