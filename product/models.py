from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField()
    price = models.IntegerField()
    in_stock = models.BooleanField(default=True)

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField() 
    caption = models.CharField()
