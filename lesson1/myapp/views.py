from django.shortcuts import render

# Create your views here.
from .models import Product
from .serializers import ProductSerializer
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class ProductListView(generics.ListAPIView):
   
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter] 
    filterset_fields = ['category', 'price', 'is_active']
    search_fields = ['name', 'description']


class ProductCreateView(generics.CreateAPIView):
    queryset = Product.objects.all() 
    serializer_class = ProductSerializer

