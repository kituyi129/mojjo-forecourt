from django.urls import path
from .views import productListview

urlpatterns = [
    path("products/", productListview.as_view(), name="product_details"),
    
    # path("product/<slug:slug>/", products_details, name="product_details"),
   
]
