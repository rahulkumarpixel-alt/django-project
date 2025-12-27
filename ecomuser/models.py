from django.db import models

# Create your models here.


class Users(models.Model):
	name = models.CharField(max_length=200)
	email = models.CharField(max_length=200)
	pasword = models.CharField(max_length=200)

	def __str__(self):

		return self.email