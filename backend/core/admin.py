from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (Products, User,Vendor,Category, Cart, CartItem, Payment, Review, Order, OrderItem)

class CustomerUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("extra info", {"fields": ("role", "phone" ,"profile_image")}),
    )
    
    add_fieldsets= UserAdmin.add_fieldsets + (
        ("extra info", {"fields": ("role", "phone", "profile_image")}),
    )            
    
    list_display =("username", "email", "role", "is_staff")
    list_filter =("role", "is_staff")
    

#=========================vendor=======================
class VendorAdmin(admin.ModelAdmin):
    list_display = ("company_name", "user", "is_approved")
    list_filter = ("is_approved",)
    search_fields = ("company_name",)

#=========================CATEGORY=======================
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

#=========================PRODUCT=======================
class ProductAdmin(admin.ModelAdmin):
    list_display = ("station_name", "price", "stock", "is_active")
    list_filter = ("vendor","is_active")
    search_fields = ("title",)
    prepopulated_fields = {"slug": ("station_name",)}

#=========================CART=======================
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


class CartAdmin(admin.ModelAdmin):
    list_display = ("user",)
    inlines = [CartItemInline]

#=========================CART ORDER ITEM=======================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "total_amount")
    list_filter = ("status",)
    inlines = [OrderItemInline]


class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "product", "vendor", "quantity", "price")
    list_filter = ("vendor",)

#=========================PAYMENT=======================
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("order", "method", "amount", "status")
    list_filter = ("method", "status")

#=========================REVIEWS=======================
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "rating")
    list_filter = ("rating",)

#=========================REGISTRATION TO ADMIN BACKEND=======================

admin.site.register(User, CustomerUserAdmin)
admin.site.register(Vendor, VendorAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Products, ProductAdmin)
admin.site.register(Cart, CartAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem, OrderItemAdmin)
admin.site.register(Payment, PaymentAdmin)
admin.site.register(Review, ReviewAdmin)

