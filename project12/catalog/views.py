from django.shortcuts import render
from .models import products
from .serializers import Productserializer
from rest_framework import viewsets

class ProductViewSet(viewsets.ModelViewSet):
    queryset = products.objects.all()
    serializer_class = Productserializer