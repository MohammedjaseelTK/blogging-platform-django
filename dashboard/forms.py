from django import forms
from blog.models import Category, Blog
from django.contrib.auth.models import User, Group


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category

        fields = ['name']
        
class BlogForm(forms.ModelForm):

    class Meta:
        model = Blog

        fields = [
            'category',
            'title',
            'image',
            'short_description',
            'content',
            'status',
            'is_featured',
        ]
    
class UserForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

    group = forms.ModelChoiceField(
        queryset=Group.objects.all()
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password',
        ]