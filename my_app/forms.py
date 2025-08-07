from django import forms
from my_app.models.category_model import Category
from my_app.models.product_model import Product
from my_app.models.staff_model import Staff
from my_app.models.position_model import Position 
from my_app.models.teacher_model import Teacher
from my_app.models.subject_model import Subject  
from my_app.models.unit_model import Unit  
from my_app.models.payment_method_model import PaymentMethod  
from my_app.models.tag_model import Tag  
from my_app.models.blog_model import Blog  

from my_app.models.varient_model import Varient  
from my_app.models.permission_model import Permission




class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'is_active']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'quantity', 'category', 'unit', 'is_active']


class PositionForm(forms.ModelForm):
    class Meta:
        model = Position
        fields = ['position_name']

class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['first_name', 'last_name', 'gender', 'date_of_birth', 'position']
        

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        # fields = '__all__'
        exclude = ['created_by', 'updated_by', 'created_at', 'updated_at']

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        # fields = '__all__'
        # fields = ['subject_name', 'created_by', 'updated_by']
        exclude = ['created_by', 'updated_by', 'created_at', 'updated_at']

        
class UnitForm(forms.ModelForm):
    class Meta:
        model = Unit
        fields = ['name']


class PaymentMethodForm(forms.ModelForm):
    class Meta:
        model = PaymentMethod
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['image', 'title', 'content']


class VarientForm(forms.ModelForm):
    class Meta:
        model = Varient
        fields = ['product', 'unit', 'price', 'quantity']


class PermissionForm(forms.ModelForm):
    class Meta:
        model = Permission
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }
