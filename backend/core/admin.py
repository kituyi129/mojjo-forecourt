from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Products, User,Vendor

admin.site.register(Products)

class CustomerUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("extra info", {"fields": ("role", "phone" ,"profile_image")}),
    )
    
    add_fieldsets= UserAdmin.add_fieldsets + (
        ("extra info", {"fields": ("role", "phone", "profile_image")}),
    )            
    
    list_display =("username", "email", "role", "is_staff")
    list_filter =("role", "is_staff")
    
admin.site.register(User, CustomerUserAdmin)


#=========================vendor=======================
admin.site.register(Vendor)