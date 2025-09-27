from django.db import models

# Create your models here.
class products(models.Model):
    product_name= models.CharField(max_length=100)
    product_id= models.CharField(max_length=100)
    
    product_availability= models.BooleanField(default=True)
    product_image = models.ImageField(upload_to='product_images/', blank=True, null=True)