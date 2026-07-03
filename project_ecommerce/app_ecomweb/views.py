from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def landing_page(request):
    context = {
        "title": "Django Workshop",
        "subtitle": "NCIT | BCA 2026",
        "message": "Welcome to the Django Workshop",
        "year": 2026
    }
    return render(request, 'landing.html',context)

def about_page(request):
    context = {
        "title": "About Us",
        "products": ["Product 1","Product 2","Product 3"],
    }
    return render(request, 'pages/about.html', context)

def faq_page(request):
    return render(request, 'pages/faq.html')

def dashboard_page(request):
    return render(request,'pages/dashboard.html')
