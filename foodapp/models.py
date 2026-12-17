from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class OrderModel(models.Model):
    STATUS_CHOICES = (
        ("pending", "pending"),
        ("delivered", "delivered"),
        ("pending","pending"),
        ("prepared","prepared"),
        ("cancelled","cancelled")
    )
    FOOD_CHOICES=(
        ("Breakfast","Breakfast"),
        ("Maincourse","Maincourse"),
        ("snacks","snacks"),
        ("dessert","dessert"),
        ("beverages","beverages")

    )
    customer_name=models.CharField(max_length=20, null=False, blank=False)
    food_name=models.CharField(max_length=20, null=False, blank=False)
    category=models.CharField(max_length=20,choices=FOOD_CHOICES)
    quantity=models.IntegerField(null=False, blank=False)
    price=models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    order_date=models.DateField(auto_now_add=True)
    delivery_address=models.TextField(null=False, blank=False)
    status=models.CharField(max_length=20, default="pending", choices=STATUS_CHOICES)




   