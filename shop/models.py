from django.db import models

class Library(models.Model):
	title=models.CharField(max_length=100)
	author=models.CharField(max_length=100)
	price=models.IntegerField()
	quantity=models.IntegerField()
	photo=models.ImageField(upload_to='books/',blank=True,null=True)
	def __str__(self):
		return f'{self.title}-{self.author}'
# Create your models here.
