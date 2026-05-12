from django.urls import path
from . import views

urlpatterns = [
    path('main/', views.main, name='main'),
    path('users/', views.users, name='users'),
    path('blogs/', views.blogs, name='blogs'),
    path('blogs/<int:id>/', views.blogdetails, name='blogdetails'),
    path('categories/', views.categories, name='categories'),
    path('comments/', views.comments, name='comments'),
]