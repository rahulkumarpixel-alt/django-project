from django.db import models

# Create your models here.

class Contact(models.Model):

	name = models.CharField(max_length = 100)
	email = models.CharField(max_length = 100)
	phone = models.CharField(max_length = 100)
	address = models.TextField()
	image = models.ImageField(upload_to='profile/',max_length=255,null=True,default=False)

	def __str__(self):

		return self.name


class TodoList(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    time = models.TimeField(auto_now_add=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title