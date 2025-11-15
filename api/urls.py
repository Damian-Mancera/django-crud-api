from django.urls import path, include
from rest_framework import routers
from .views import ProductoViewSet, vista_html

router = routers.DefaultRouter()
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('productos_html/', vista_html),
]
