from django.shortcuts import render,redirect
from app_products.forms import ProductCategoryForm, ProductForm, ProductImageForm
from app_products.models import ProductImage,ProductCategory,Product

# Create your views here.
def product_category_create(request):
    if request.method == "POST":
        # category_name = request.POST["category_name"]
        request_data = request.POST
        form_data = ProductCategoryForm(request_data)

        if form_data.is_valid():
            form_data.save()
            return redirect("category.create")
        
    category_form = ProductCategoryForm()
    context = {
        "category_form":category_form
    }
    return render(request, "categories/category_create.html", context)
        
def product_create(request):
    if request.method == "POST":
        request_data = request.POST
        form_data = ProductForm(request_data)    

        if form_data.is_valid():
            form_data.save()
            return redirect("category.create")
        
    else:
        product_form = ProductForm()
        context = {
            "product_form":product_form
        }
        return render(request,"products/product_create.html",context)

def product_index(request):
    products = Product.objects.all()
    context = {
        "products":products
    }
    return render(request,"products/product_index.html",context)


   