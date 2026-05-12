from django.shortcuts import render
from .models import *

def main(request):
    return render(request,'main.html')

# صفحة التدوين
def blogs(request):
    posts = Post.objects.all()
    return render(request,'blogs.html',{'posts':posts})
# صفحة التفاصيل
def blogdetails(request,id):
    post = Post.objects.get(id=id)
    return render(request,'blogdetails.html',{'post':post})
def users(request):
    users = User.objects.all()
    return render(request,'users.html',{'users': users})
def comments(request):
    comments = Comment.objects.all()
    return render(request,'comments.html',{'comments':comments})
def categories(request):
    categories = Category.objects.all()
    return render(request,'categories.html',{'categories':categories})

