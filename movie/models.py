from django.db import models


class Movie(models.Model): 

	title = models.CharField(max_length=100)
	year = models.IntegerField() 
	genre = models.CharField(max_length=100)
	during = models.CharField(max_length= 300)
	desc = models.TextField()
	poster = models.FileField(upload_to='image/')	
	rejisor = models.CharField(max_length=300)
	actor = models.TextField()
	

	def __str__(self):
		return self.title