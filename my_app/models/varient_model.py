from django.db import models
from my_app.models.product_model import Product
from my_app.models.unit_model import Unit


class Varient(models.Model):
  
    

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

    def __str__(self):
        return f"{self.product.name} - {self.unit.name}"

