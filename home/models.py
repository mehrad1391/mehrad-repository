from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    
    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    
    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    ordered_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'order #{self.id} by {self.customer}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    

    def save(self, *args, **kwargs):
        if not self.price:
            self.price = self.product.price
        if self.pk is None:
            if self.product.stock < self.quantity:
                raise ValueError("موجودی کافی نیست")
            self.product.stock -= self.quantity
            self.product.save()
        super().save(*args, **kwargs)