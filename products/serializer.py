from rest_framework import serializers
from .models import ProductsModel

class ProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductsModel
        fields = ['name', 'description', 'price', 'created_at', 'updated_at']
