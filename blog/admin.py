from django.contrib import admin
from .models import Category, Blog, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug']


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'title',
        'author',
        'category',
        'is_featured',
        'created_at'
    ]

    list_filter = [
        'category',
        'is_featured'
    ]

    search_fields = [
        'title'
    ]
    
admin.site.register(Comment)