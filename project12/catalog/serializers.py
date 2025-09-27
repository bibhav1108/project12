from rest_framework import serializers
from .models import products

class Productserializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = products
        fields = '__all__'
