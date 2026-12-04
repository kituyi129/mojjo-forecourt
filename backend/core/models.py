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
    user=models.OneToOneField(User, on_delete = models.CASCADE)
    shop_name =models.CharField(max_length=100)
    logo=models.ImageField(upload_to="vendor/logos", blank=True, null =True)
    is_approved =models.BooleanField(default=False)

def __str__(self):
    return self.shop_name


class Products(models.Model):
    Title=models.CharField(max_length=200)
    Slug=models.SlugField(unique= True, blank=False)
    image=models.ImageField("products", blank=True, unique=False)
    Description = models.TextField(blank=True)
    Price =models.DecimalField(max_digits=10, decimal_places=2)
    Stock =models.PositiveIntegerField(default =0)
    is_active =models.BooleanField(default = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now= True)
   
   
    def __str__(self):
        return f"{self.Title} - Stocks:-{self.Stock}"