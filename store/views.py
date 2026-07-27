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


def product_detail(request, slug):
    product = get_object_or_404(Products, slug=slug)
    context = {'product': product}
    return render(request, 'store/product_detail.html', context)
