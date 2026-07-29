from django.shortcuts import render
from django.http import HttpResponse
from . models import Category, Products
from django.shortcuts import get_object_or_404

def index(request):

    all_products = Products.objects.all()

    context = {'my_products': all_products}

    return render(request, 'store/index.html', context)


def categories(request):

    categories = Category.objects.all()

    all_categories = {'categories': categories}

    return all_categories

def category_detail(request, category_slug=None):
    category = get_object_or_404(Category, slug=category_slug)
    products = Products.objects.filter(category=category)
    context = {'category': category, 'products': products}
    return render(request, 'store/category_detail.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Products, slug=slug)
    context = {'product': product}
    return render(request, 'store/product_detail.html', context)
