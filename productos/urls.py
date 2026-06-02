from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductosViewSet, SaboresViewSet

router = DefaultRouter()
router.register(r"Sabores", SaboresViewSet, basename="Sabores")
router.register(r"Productos", ProductosViewSet, basename="Productos")

urlpatterns = []
urlpatterns += router.urls

