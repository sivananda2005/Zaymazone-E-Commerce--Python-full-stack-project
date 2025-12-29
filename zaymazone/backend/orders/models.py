from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from decimal import Decimal

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        # Convert MongoDB Decimal128 → Python Decimal
        price = Decimal(self.product.price.to_decimal())
        return price * self.quantity

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"
