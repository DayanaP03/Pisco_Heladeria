from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Sabores, Productos
from .serializers import SaboresSerializer, ProductosSerializer, SaboresSerializer, ProductosSerializer
from .permissions import IsAdminOrReadOnly

class SaboresViewSet(viewsets.ModelViewSet):
    queryset = Sabores.objects.all().order_by("id")
    serializer_class = SaboresSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["nombre"]
    ordering_fields = ["id", "nombre"]

class ProductosViewSet(viewsets.ModelViewSet):
    queryset = Productos.objects.select_related("sabores").all().order_by("-id")
    serializer_class = ProductosSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["sabores"]
    search_fields = ["nombre", "codigo", "precio", "costo"]
    ordering_fields = ["sabores","codigo" ,"precio", "costo", "estado"]


    def get_queryset(self):
        qs = super().get_queryset()
        anio_min = self.request.query_params.get("anio_min")
        anio_max = self.request.query_params.get("anio_max")
        if anio_min:
            qs = qs.filter(anio__gte=int(anio_min))
        if anio_max:
            qs = qs.filter(anio__lte=int(anio_max))
        return qs

    def get_permissions(self):
        # Público: SOLO listar vehículos
        if self.action == "list":
            return [AllowAny()]
        return super().get_permissions()