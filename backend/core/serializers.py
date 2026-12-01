from rest_framework import serializers
from .models import Products

class productSerializer(serializers.ModelSerializer):
    class Meta:
        model=Products
        fields = ("id", "Title", "Slug", "image", "Description", "Price", "Stock", "is_active",
                     "created_at", "updated_at")