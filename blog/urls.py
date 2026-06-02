from django import views
from django.urls import path
from .views import *

urlpatterns = [
    path('', blog_list, name='blog_list'),

    path('search/', search, name='search'),

    path('category/<slug:slug>/', posts_by_category, name='posts_by_category'),

    path('<slug:slug>/', blog_detail, name='blog_detail'),
    
    path('<slug:slug>/comment/', add_comment, name='add_comment'),
]