from django.urls import path
from app_products import views

urlpatterns = [
    path('category/create/',views.product_category_create,name='category.create'),
    path('create/',views.product_create,name='product.create'),
    path('list/',views.product_index,name='product.index')
]