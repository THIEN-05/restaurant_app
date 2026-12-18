from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    pass

class UserProfile(models.Model):
    pass

class ChefProfile(models.Model):
    pass

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description=models.TextField()
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class BaseModel(models.Model):
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Dish(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    description=models.TextField(null=False)
    image=models.ImageField(upload_to="restaurants/%Y/%m", null=True)
    price=models.DecimalField(decimal_places=2, max_digits=10)
    ingredients=models.TextField(null=False)
    preparation_minutes=models.PositiveIntegerField(default=0)
    is_available=models.BooleanField(default=True)
    category=models.ForeignKey(Category, on_delete=models.PROTECT)

    def __str__(self):
        return self.name

class Menu(models.Model):
    pass

class MenuItem(models.Model):
    pass

class RestaurantTable(models.Model):
    pass

class TableSession(models.Model):
    pass

class Reservation(models.Model):
    pass

class Order(models.Model):
    pass

class OrderItem(models.Model):
    pass

class Invoice(models.Model):
    pass

class Review(models.Model):
    pass

class Payment(models.Model):
    pass

