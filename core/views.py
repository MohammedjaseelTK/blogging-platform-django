from django.shortcuts import render
from blog.models import Category, Blog

# Create your views here.

def home(request):

    categories = Category.objects.all()

    featured_posts = Blog.objects.filter(
        is_featured=True,
        status='Published'
    ).order_by('-created_at')[:4]

    recent_posts = Blog.objects.filter(
        status='Published'
    ).order_by('-created_at')[:6]

    context = {
        'categories': categories,
        'featured_posts': featured_posts,
        'recent_posts': recent_posts,
    }

    return render(
        request,
        'core/home.html',
        context
    )
    
def custom_404(request, exception):

    return render(
        request,
        '404.html',
        status=404
    )