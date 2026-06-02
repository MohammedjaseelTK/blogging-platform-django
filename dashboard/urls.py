from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard'),
    path('manager/', views.manager_dashboard, name='manager_dashboard'),
    
     path(
        'categories/',
        views.category_list,
        name='category_list'
    ),

    path(
        'categories/add/',
        views.add_category,
        name='add_category'
    ),

    path(
        'categories/edit/<int:id>/',
        views.edit_category,
        name='edit_category'
    ),

    path(
        'categories/delete/<int:id>/',
        views.delete_category,
        name='delete_category'
    ),
    
path(
    'posts/',
    views.post_list,
    name='post_list'
),

path(
    'posts/add/',
    views.add_post,
    name='add_post'
),

path(
    'posts/edit/<int:id>/',
    views.edit_post,
    name='edit_post'
),

path(
    'posts/delete/<int:id>/',
    views.delete_post,
    name='delete_post'
),

path('users/', views.user_list, name='user_list'),
path('users/add/', views.add_user, name='add_user'),
path('users/edit/<int:id>/', views.edit_user, name='edit_user'),
path('users/delete/<int:id>/', views.delete_user, name='delete_user'),

]


