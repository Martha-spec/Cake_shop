from django.db import models
from django.contrib.auth.models import User

class Cake(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='cakes/', blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cake = models.ForeignKey(Cake, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    date_ordered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.cake.name}"
    

class CakeOrder(models.Model):
    CAKE_CHOICES = [
        ('Chocolate Cake', 'Chocolate Cake'),
        ('Vanilla Cake', 'Vanilla Cake'),
        ('Strawberry Cake', 'Strawberry Cake'),
        ('Red Velvet Cake', 'Red Velvet Cake'),
        ('Lemon Cake', 'Lemon Cake'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    cake = models.CharField(max_length=50, choices=CAKE_CHOICES)
    quantity = models.PositiveIntegerField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Automatically saves when order is created

    def __str__(self):
        return f"{self.name} - {self.cake} x{self.quantity}"  
