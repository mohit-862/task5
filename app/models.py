from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


# Create your models here.


class Customuser(AbstractUser):
    phone = models.PositiveBigIntegerField(null = True)
    address = models.CharField(max_length=100,null=True)
    is_seller = models.BooleanField()
    def __str__(self):
        return self.first_name


class Store(models.Model):
    store_name = models.CharField(max_length=50,unique=True)
    owner  = models.ForeignKey(Customuser,on_delete=models.CASCADE)
    def __str__(self):
        return self.store_name
    

class Product(models.Model):
    title = models.CharField(max_length=30,unique=True)
    description = models.TextField()
    product_img = models.ImageField(upload_to='')
    store = models.ForeignKey(Store,on_delete=models.CASCADE)
    def __str__(self):
        return self.title
