from django.db import models

# Create your models here.
class movies(models.Model):
    movie_image = models.ImageField(upload_to='movie_images/', blank=True, null=True)  
    name= models.CharField(max_length=100)
    duration = models.PositiveIntegerField(help_text="Duration in minutes") 
    cast= models.CharField(max_length=100)
    director= models.CharField(max_length=100)
    review= models.TextField()
    rating= models.CharField(max_length=200)
    date= models.DateTimeField(auto_created=True)
   