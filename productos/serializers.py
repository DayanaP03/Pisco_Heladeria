from rest_framework import serializers
from .models import Sabores, Productos

class SaboresSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sabores
        fields = ["id", "codigopro"]

class ProductosSerializer(serializers.ModelSerializer):
    marca_nombre = serializers.CharField(source="marca.nombre", read_only=True)

    class Meta:
        model = Productos
        fields = ["nombre", "codigo ", "precio", "costo", "estado", ]