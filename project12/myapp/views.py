from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import movies
from .serializers import Movieserializer
from rest_framework import viewsets

class MovieViewSet(viewsets.ModelViewSet):
    queryset = movies.objects.all()
    serializer_class = Movieserializer