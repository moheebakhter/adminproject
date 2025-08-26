from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=50)
    Description = models.CharField(max_length=50)
    website = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=50)
    Description = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return self.name

class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.CharField(max_length=50)
    quantity = models.CharField(max_length=50)
    Description = models.CharField(max_length=50)
    is_available = models.BooleanField()
    rating = models.CharField(max_length=50)
    brandid = models.ForeignKey(Brand, on_delete=models.CASCADE)
    catid = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return self.name

class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phonenumber = models.CharField(max_length=50)
    message = models.CharField(max_length=50)
# Create your models here.
