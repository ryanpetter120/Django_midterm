from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from my_app.models.blog_model import Blog
from my_app.forms import BlogForm

def index(request):
    query = request.GET.get('q', '')
    per_page = request.GET.get('per_page', '5')
    sort = request.GET.get('sort', 'title')  # default sort field
    direction = request.GET.get('dir', 'asc')  # default direction

    # Validate per_page
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 5
    except ValueError:
        per_page = 5

    # Validate sort and direction to avoid SQL injection risks
    valid_sort_fields = ['title', 'content']
    if sort not in valid_sort_fields:
        sort = 'title'

    if direction not in ['asc', 'desc']:
        direction = 'asc'

    order_prefix = '' if direction == 'asc' else '-'
    order_by = order_prefix + sort

    blogs_list = Blog.objects.filter(
        Q(title__icontains=query) |
        Q(content__icontains=query)
    ).order_by(order_by)

    paginator = Paginator(blogs_list, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'blogs': page_obj,
        'query': query,
        'per_page': str(per_page),
        'sort': sort,
        'direction': direction,
    }
    return render(request, 'pages/blog/index.html', context)

def create_blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('blog_index')
    else:
        form = BlogForm()
    return render(request, 'pages/blog/form.html', {'form': form, 'action': 'Create'})

def edit_blog(request, id):
    blog = get_object_or_404(Blog, pk=id)
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            return redirect('blog_index')
    else:
        form = BlogForm(instance=blog)
    return render(request, 'pages/blog/form.html', {'form': form, 'action': 'Edit'})

def delete_blog(request, id):
    blog = get_object_or_404(Blog, pk=id)
    if request.method == 'POST':
        blog.delete()
        return redirect('blog_index')
    return render(request, 'pages/blog/delete_form.html', {'blog': blog})