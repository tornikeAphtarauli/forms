from django.urls import path,include
from .views import product_detail,product_list,product_create

urlpatterns = [
    path("product_list", product_list, name= "product_list"),
    path("product_detail/<int:pk>", product_detail, name = "product_detail"),
    path("product_create", product_create, name="product_create")
]
