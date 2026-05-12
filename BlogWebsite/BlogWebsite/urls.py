
from django.contrib import admin
from django.urls import path, include

#جميع روابط المشروع الاساسية
urlpatterns = [
    path('admin/', admin.site.urls),
    #ربط جميع الروابط الموجودة في blog بالمشروع
    path('', include('blog.urls')),
]
