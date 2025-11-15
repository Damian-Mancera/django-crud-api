from rest_framework import viewsets
from django.shortcuts import render
from .models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

def vista_html(request):
    return render(request, 'api/lista_productos.html')
