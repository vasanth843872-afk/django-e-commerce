from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Category(models.Model):
    img=models.ImageField(upload_to="media")
    name=models.CharField(max_length=250)
    description=models.TextField()
    
    def __str__(self):
        return self.name

class Products(models.Model):
    cat=models.ForeignKey(Category,on_delete=models.CASCADE)
    img=models.ImageField(upload_to="media")
    name=models.CharField(max_length=250)
    description=models.TextField()
    original_price=models.IntegerField()
    offer_price=models.IntegerField()
    ratings=models.FloatField()
    
    def __str__(self):
        return self.name
    
class order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    original_price=models.IntegerField()
    address=models.TextField()
    phone=models.IntegerField()
    date=models.DateTimeField(auto_now_add=True)
    
    
class cart(models.Model):
   
    
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE, null=True, blank=True)
    date=models.DateTimeField(auto_now_add=True)
    original_price=models.IntegerField()
    quantity = models.IntegerField(default=1) 
    
   