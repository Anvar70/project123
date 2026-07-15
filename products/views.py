from django.shortcuts import render
from .serializer import ProductsSerializer
from rest_framework.generics import  ListAPIView,CreateAPIView,RetrieveDestroyAPIView,RetrieveUpdateAPIView,RetrieveUpdateDestroyAPIView
from .models import ProductsModel

class ProductViews(ListAPIView):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer

class ProductCreate(CreateAPIView):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer

class ProductUpdate(RetrieveUpdateAPIView):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer

class ProductDelete(RetrieveDestroyAPIView):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer

class ProductFull(RetrieveUpdateDestroyAPIView):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer