from django.db import models
from django.forms.fields import CharField

# جدول التصنيفات
class Category(models.Model):
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name

# جدول المستخدمين
class User(models.Model):
    username= models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    password = models.CharField(max_length=100)
    def __str__(self):
        return self.username

# جدول المنشورات
#عنوان المنشور, محتوى المنشور, ربط المنشور بالتصنيف, تاريخ النشر
class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    date = models.DateField(null=True)
    def __str__(self):
        return self.title


# جدول التعليقات
class Comment(models.Model):
    #ربط التعليق بالمنشور و المستخدم
    PostId = models.ForeignKey(Post, on_delete=models.CASCADE)
    UserId = models.ForeignKey(User, on_delete=models.CASCADE)
    #المحتوى وتاريخ النشر
    content = models.TextField(max_length=255)
    DatePosted = models.DateField(null=True)



