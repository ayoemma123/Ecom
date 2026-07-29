from django.db import models
from django.urls import reverse

class Category(models.Model):

    name = models.CharField(max_length=255, db_index=True)

    slug = models.SlugField(max_length=255, unique=True)

    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

    def get_absolute_url(self):

        return reverse('category_detail', args=[self.slug])

class Products(models.Model):

    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, null=True)

    title = models.CharField(max_length=255, db_index=True)

    slug = models.SlugField(max_length=255, unique=True)

    brand = models.CharField(max_length=255, default='un-branded')

    description = models.TextField(blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    image = models.ImageField(upload_to='images/', blank=True)

    #available = models.BooleanField(default=True)

    #created = models.DateTimeField(auto_now_add=True)

    #updated = models.DateTimeField(auto_now=True)

    class Meta:

        verbose_name = 'product'

        verbose_name_plural = 'products'


    def __str__(self):

        return self.title



    def get_absolute_url(self):

        return reverse('product_detail', args=[self.slug])