from rest_framework import serializers
from .models import movies

class Movieserializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = movies
        fields = '__all__'
