from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,ProductImage
from .forms import ProductForm
# Create your views here.

def product_list(request):
    products =  Product.objects.all()
    return render(request, "product_list.html", {"products":products})

def product_detail(request,pk):
    product = get_object_or_404(Product,pk=pk)
    return render(request, "product_detail.html", {"product":product})

def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
        
    else:
        form = ProductForm()
    
    return render(request,"product_create.html", {"form":form})
