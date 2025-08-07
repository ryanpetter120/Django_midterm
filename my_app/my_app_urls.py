
from django.contrib import admin
from django.urls import path, include
from .views import category_view, home_view, content_view, product_view, position_view, staff_view,teacher_view, subject_view, unit_view, payment_method_view, tag_view, blog_view,varient_view, permission_view, user_view, auth_view




urlpatterns = [
    path("", home_view.home),
    path("content", content_view.content, name="content"),


     path('login/', auth_view.login_view, name='login'),
    path('logout/', auth_view.logout_view, name='logout'),

    path('category/index/', category_view.index, name='category_index'),
    path('category/create/', category_view.create_category, name='create_category'),
    path('category/edit/<int:id>/', category_view.edit_category, name='edit_category'),
    path('category/delete/<int:id>/', category_view.delete_category, name='delete_category'),

    path('product/index/', product_view.index, name='product_index'),
    path('product/create/', product_view.create_product, name='create_product'),
    path('product/edit/<int:id>/', product_view.edit_product, name='edit_product'),
    path('product/delete/<int:id>/', product_view.delete_product, name='delete_product'),


    path('position/index/', position_view.index, name='position_index'),
    path('position/create/', position_view.create_position, name='create_position'),
    path('position/edit/<int:id>/', position_view.edit_position, name='edit_position'),
    path('position/delete/<int:id>/', position_view.delete_position, name='delete_position'),


    path('staff/index/', staff_view.index, name='staff_index'),
    path('staff/create/', staff_view.create_staff, name='create_staff'),
    path('staff/edit/<int:id>/', staff_view.edit_staff, name='edit_staff'),
    path('staff/delete/<int:id>/', staff_view.delete_staff, name='delete_staff'),


    path('teacher/index/', teacher_view.index, name='teacher_index'),
    path('teacher/create/', teacher_view.create_teacher, name='create_teacher'),
    path('teacher/edit/<int:id>/', teacher_view.edit_teacher, name='edit_teacher'),
    path('teacher/delete/<int:id>/', teacher_view.delete_teacher, name='delete_teacher'),



    path('subject/index/', subject_view.index, name='subject_index'),
    path('subject/create/', subject_view.create_subject, name='create_subject'),
    path('subject/edit/<int:id>/', subject_view.edit_subject, name='edit_subject'),
    path('subject/delete/<int:id>/', subject_view.delete_subject, name='delete_subject'),


    path('unit/index/', unit_view.index, name='unit_index'),
    path('unit/create/', unit_view.create_unit, name='create_unit'),
    path('unit/edit/<int:id>/', unit_view.edit_unit, name='edit_unit'),
    path('unit/delete/<int:id>/', unit_view.delete_unit, name='delete_unit'),


    path('payment-method/index/', payment_method_view.index, name='payment_method_index'),
    path('payment-method/create/', payment_method_view.create_payment_method, name='payment_method_create'),
    path('payment-method/edit/<int:id>/', payment_method_view.edit_payment_method, name='payment_method_edit'),
    path('payment-method/delete/<int:id>/', payment_method_view.delete_payment_method, name='payment_method_delete'),



    path('tag/index/', tag_view.index, name='tag_index'),
    path('tag/create/', tag_view.create_tag, name='create_tag'),
    path('tag/edit/<int:id>/', tag_view.edit_tag, name='edit_tag'),
    path('tag/delete/<int:id>/', tag_view.delete_tag, name='delete_tag'),

    
    path('blog/index/', blog_view.index, name='blog_index'),
    path('blog/create/', blog_view.create_blog, name='create_blog'),
    path('blog/edit/<int:id>/', blog_view.edit_blog, name='edit_blog'),
    path('blog/delete/<int:id>/', blog_view.delete_blog, name='delete_blog'),

      
    path('varient/index/', varient_view.index, name='varient_index'),
    path('varient/create/', varient_view.create_varient, name='create_varient'),
    path('varient/edit/<int:id>/', varient_view.edit_varient, name='edit_varient'),
    path('varient/delete/<int:id>/', varient_view.delete_varient, name='delete_varient'),



    # path('permission/index/', permission_view.index, name='permission_index'),
    # path('permission/create/', permission_view.create_permission, name='create_permission'),
    # path('permission/edit/<int:id>/', permission_view.edit_permission, name='edit_permission'),
    # path('permission/delete/<int:id>/', permission_view.delete_permission, name='delete_permission'),


    path('user/index', user_view.user_index, name='user_index'),
    path('user/create/', user_view.user_create, name='user_create'),
    path('user/edit/<int:id>/', user_view.user_edit, name='user_edit'),
    path('user/delete/<int:id>/', user_view.user_delete, name='user_delete'),


    path('permission/index/', permission_view.permission_index, name='permission_index'),
    path('permission/create/', permission_view.permission_create, name='permission_create'),
    path('permission/edit/<int:id>/', permission_view.permission_edit, name='permission_edit'),
    path('permission/delete/<int:id>/', permission_view.permission_delete, name='permission_delete'),



]

