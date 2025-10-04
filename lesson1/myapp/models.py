from django.db import models

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)               # Product name
    description = models.TextField(blank=True)            # Optional description
    category = models.CharField(max_length=50)            # Category name
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Product price
    is_active = models.BooleanField(default=True)         # Active status

    def __str__(self):
        return self.name
