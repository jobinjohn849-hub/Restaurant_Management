from django.db import models


# Create your models here.

class Food(models.Model):

    CATEGORY_CHOICES = [
    ('Starter', 'Starter'),
    ('Main','Main'),
    ('Course','Course'),
    ('Dessert','Dessert'),
    ('Beverages','Beverages')
 
]

    FOOD_CHOICES =[
        ('Veg','Veg'),
        ('Non-Veg','Non-Veg'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=30,choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    food_type =models.CharField(max_length=30,choices=FOOD_CHOICES)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return f"Food:{self.name}"