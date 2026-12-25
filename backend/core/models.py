from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

class User(AbstractUser):
    ROLE_CHOICES = [("customer", "customer"),
                    ("vendor", "vendor"),
                    ("admin", "admin")
             
            ]
    role = models.CharField(max_length=10 , choices= ROLE_CHOICES, default= "customer")
    profile_image=models.ImageField(upload_to="profile/images/", blank=True, null=True)
    phone = models.CharField(max_length=20, blank =True)

    def __str__(self):
        return self.username

#===================VENDOR=======================#
class Vendor(models.Model):
    user =models.OneToOneField(User, on_delete = models.CASCADE)
    company_name =models.CharField(max_length=100)
    company_description =models.TextField(blank =True)
    logo =models.ImageField(upload_to="vendor/logos", blank=True, null =True)
    is_approved =models.BooleanField(default=False)


    def __str__(self):
        return self.company_name

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name
class Products(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, null=True,blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    station_name=models.CharField(max_length=200)
    slug=models.SlugField(unique= True, blank=False)
    image=models.ImageField("products", blank=True, unique=False)
    description = models.TextField(blank=True)
    price =models.DecimalField(max_digits=10, decimal_places=2)
    stock =models.PositiveIntegerField(default =0)
    is_active =models.BooleanField(default = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now= True)
   
   
    def __str__(self):
        return f"{self.station_name} - Stocks:-{self.station_name}"
    
    
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Cart of {self.user.username}"
    
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.station_name}"

class Order(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("shipped", "Shipped"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.username}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.SET_NULL, null=True)
    vendor = models.ForeignKey(Vendor, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # price when ordered

    def __str__(self):
        return f"{self.quantity} x {self.product}"

class Payment(models.Model):
    METHOD_CHOICES = [
        ("card", "Card"),
        ("mobile_money", "Mobile Money"),
        ("cash", "Cash on Delivery"),
    ]
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("paid", "Paid"),
        ("failed", "Failed"),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    method = models.CharField(max_length=15, choices=METHOD_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    transaction_id = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id} - {self.status}"


class Review(models.Model):
    RATING_CHOICES = [(1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")]

    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField(blank=True)

    def __str__(self):
        return f"{self.product.title} - {self.rating}/5"
