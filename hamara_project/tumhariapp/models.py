from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=50)
    Description = models.CharField(max_length=50, default="No description")  # ✅ default added
    website = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=50)
    Description = models.CharField(max_length=50, default="No description")  # ✅ default added
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.CharField(max_length=50)
    quantity = models.CharField(max_length=50)
    Description = models.CharField(max_length=50, default="No description")  # ✅ default added
    is_available = models.BooleanField(default=True)  # ✅ safe default
    rating = models.CharField(max_length=50, default="0")  # ✅ safe default
    brandid = models.ForeignKey(Brand, on_delete=models.CASCADE)
    catid = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phonenumber = models.CharField(max_length=50, default="0000000000")  # ✅ default added
    message = models.CharField(max_length=50, default="")  # ✅ safe default

    def __str__(self):
        return self.name
