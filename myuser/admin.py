from django.contrib import admin
from myuser.models import Contact
from myuser.models import TodoList

# Register your models here.

admin.site.register(Contact)
admin.site.register(TodoList)