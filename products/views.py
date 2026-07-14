from rest_framework.viewsets import ModelViewSet
from .models import ProductsModel
from .serializer import ProductsSerializer


class ProductsView(ModelViewSet):
    queryset = ProductsModel.objects.all()
    serializer_class = ProductsSerializer