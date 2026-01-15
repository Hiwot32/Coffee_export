from django.db import models

# Create your models here.

class CoffeeType(models.Model):
    coffee_id = models.AutoField(primary_key=True)
    coffee_name = models.CharField(max_length=100)
    origin_region = models.CharField(max_length=100)
    roast_level = models.CharField(max_length=50)
    price_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image_url = models.URLField(max_length=500, blank=True)
    status = models.CharField(max_length=20, default="available")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.coffee_name


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    role = models.CharField(max_length=50)  
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    hire_date = models.DateField()
    status = models.CharField(max_length=20, default="active")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Destination(models.Model):
    destination_id = models.AutoField(primary_key=True)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    port_name = models.CharField(max_length=100)
    shipping_method = models.CharField(max_length=20)  
    estimated_delivery_days = models.IntegerField()
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.country} - {self.city}"


class Quantity(models.Model):
    quantity_id = models.AutoField(primary_key=True)
    coffee = models.ForeignKey(CoffeeType, on_delete=models.CASCADE)
    available_kg = models.PositiveIntegerField()
    reserved_kg = models.PositiveIntegerField(default=0)
    warehouse_location = models.CharField(max_length=100)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.coffee.coffee_name} - {self.available_kg}kg"


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20) 
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name
    
class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    coffee = models.ForeignKey(CoffeeType, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    quantity_kg = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    order_status = models.CharField(max_length=20, default="pending")
    payment_status = models.CharField(max_length=20, default="unpaid")

    def __str__(self):
        return f"Order #{self.order_id}"






