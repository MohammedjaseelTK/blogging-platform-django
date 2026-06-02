from django.shortcuts import redirect, render
from .models import Blog
from django.shortcuts import render, get_object_or_404
from .models import Blog, Category
from django.db.models import Q
from .forms import CommentForm
from .models import Comment
from django.contrib.auth.decorators import login_required
# Create your views here.

def blog_list(request):

    blogs = Blog.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'blog/blog_list.html',
        {'blogs': blogs}
    )
    
def posts_by_category(request, slug):

    category = get_object_or_404(
        Category,
        slug=slug
    )

    posts = Blog.objects.filter(
        category=category
    )

    return render(
        request,
        'blog/category_posts.html',
        {
            'category': category,
            'posts': posts
        }
    )

def blog_detail(request, slug):

    post = get_object_or_404(
        Blog,
        slug=slug
    )

    comments = Comment.objects.filter(
        post=post
    ).order_by('-created_at')

    form = CommentForm()

    related_posts = Blog.objects.filter(
        category=post.category
    ).exclude(
        id=post.id
    )[:3]

    context = {
        'post': post,
        'comments': comments,
        'form': form,
        'related_posts': related_posts,
    }

    return render(
        request,
        'blog/blog_detail.html',
        context
    )
    
def search(request):
    keyword = request.GET.get('keyword')

    blogs = Blog.objects.filter(
        Q(title__icontains=keyword) |
        Q(content__icontains=keyword)
    )

    return render(
        request,
        'blog/search.html',
        {
            'blogs': blogs,
            'keyword': keyword
        }
    )
    
@login_required
def add_comment(request, slug):

    post = get_object_or_404(
        Blog,
        slug=slug
    )

    if request.method == 'POST':

        form = CommentForm(
            request.POST
        )

        if form.is_valid():

            comment = form.save(
                commit=False
            )

            comment.post = post
            comment.user = request.user

            comment.save()

    return redirect(
        'blog_detail',
        slug=slug
    )