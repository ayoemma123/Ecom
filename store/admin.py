from django.contrib import admin
from .models import Products, Category



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    prepopulated_fields = {'slug': ('name',)}


@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):

    prepopulated_fields = {'slug': ('title',)}