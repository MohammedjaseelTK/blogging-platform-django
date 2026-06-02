from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import manager_required
from django.contrib.auth.models import User, Group
from blog.models import Blog, Category, Comment
from .forms import CategoryForm, BlogForm, UserForm


from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)


@login_required
@manager_required
def manager_dashboard(request):

    return render(
        request,
        'dashboard/manager_dashboard.html'
    )

@login_required
def dashboard_home(request):

    total_posts = Blog.objects.count()

    published_posts = Blog.objects.filter(
        status='Published'
    ).count()

    draft_posts = Blog.objects.filter(
        status='Draft'
    ).count()

    category_count = Category.objects.count()

    total_users = User.objects.count()

    total_comments = Comment.objects.count()

    context = {
        'total_posts': total_posts,
        'published_posts': published_posts,
        'draft_posts': draft_posts,
        'category_count': category_count,
        'total_users': total_users,
        'total_comments': total_comments,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )
    
@login_required
def category_list(request):

    categories = Category.objects.all()

    return render(
        request,
        'dashboard/category_list.html',
        {'categories': categories}
    )
@login_required
def add_category(request):

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('category_list')

    else:

        form = CategoryForm()

    return render(
        request,
        'dashboard/category_form.html',
        {'form': form}
    )
@login_required
def edit_category(request, id):

    category = get_object_or_404(
        Category,
        id=id
    )

    if request.method == 'POST':

        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            return redirect(
                'category_list'
            )

    else:

        form = CategoryForm(
            instance=category
        )

    return render(
        request,
        'dashboard/category_form.html',
        {'form': form}
    )
@login_required
def delete_category(request, id):

    category = get_object_or_404(
        Category,
        id=id
    )

    category.delete()

    return redirect(
        'category_list'
    )
    
@login_required
def post_list(request):

    posts = Blog.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'dashboard/post_list.html',
        {'posts': posts}
    )
    
@login_required
def add_post(request):

    if request.method == 'POST':

        form = BlogForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            post = form.save(commit=False)

            post.author = request.user

            post.save()

            return redirect(
                'post_list'
            )

    else:

        form = BlogForm()

    return render(
        request,
        'dashboard/post_form.html',
        {'form': form}
    )
    
@login_required
def edit_post(request, id):

    post = get_object_or_404(
        Blog,
        id=id
    )

    if request.method == 'POST':

        form = BlogForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():

            form.save()

            return redirect(
                'post_list'
            )

    else:

        form = BlogForm(
            instance=post
        )

    return render(
        request,
        'dashboard/post_form.html',
        {'form': form}
    )
    
@login_required
def delete_post(request, id):

    post = get_object_or_404(
        Blog,
        id=id
    )

    post.delete()

    return redirect(
        'post_list'
    )
    
@login_required
@manager_required
def user_list(request):

    users = User.objects.all()

    return render(
        request,
        'dashboard/user_list.html',
        {'users': users}
    )
    


@login_required
@manager_required
def add_user(request):

    if request.method == 'POST':

        form = UserForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            group = form.cleaned_data['group']
            user.groups.add(group)

            return redirect('user_list')

    else:
        form = UserForm()

    return render(
        request,
        'dashboard/user_form.html',
        {'form': form}
    )
    
@login_required
@manager_required
def edit_user(request, id):

    user = get_object_or_404(
        User,
        id=id
    )

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        group_id = request.POST.get('group')

        user.username = username
        user.email = email
        user.save()

        user.groups.clear()

        if group_id:
            user.groups.add(group_id)

        return redirect('user_list')

    groups = Group.objects.all()

    return render(
        request,
        'dashboard/edit_user.html',
        {
            'user_obj': user,
            'groups': groups
        }
    )
    
@login_required
@manager_required
def delete_user(request, id):

    user = get_object_or_404(
        User,
        id=id
    )

    user.delete()

    return redirect('user_list')