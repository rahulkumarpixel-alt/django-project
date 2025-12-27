from django.contrib import admin
from django.urls import path,include
from .import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('ecomsignup/',views.signup),
    path('ecomsignin/',views.signin,name='signin'),
    path('ecomlogout/',views.logout,name='logout'),
    path('ecomforget/',views.forget,name='forget'),
    path('ecommail/',views.usermail,name='useremail'),
    
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)