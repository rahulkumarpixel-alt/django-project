from django.contrib import admin
from django.urls import path
from .import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
     path('myurl/', views.fun),
     path('', views.cal),
     path('home/',views.mycollege,name='launch'),
     path('about/',views.about,name='abt'),
     path('contact/',views.contact,name='cnt'),
     path('blog/',views.blog,name='blog'),
     path('course/',views.course,name='crs'),
     path('signup/',views.signup,name='signup'),
     path('signin/',views.signin,name='signin'),
     path('weather/',views.weather,name='weather'),
     path('covid/',views.covid,name='covid'), 
     path('contact-form/',views.contact_form,name='contact_form'), 
     path('todo_list/',views.todo_list), 
     path('admin/', admin.site.urls),

     
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)