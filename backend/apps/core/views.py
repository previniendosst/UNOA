from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework import filters

from config.pagination import Paginacion
from .models import Inventario
from .serializers import (
    InventarioListRetrieveSerializer,
    InventarioCreateUpdateSerializer,
)
from config.mixins import ProtectedForeignKeyDeleteMixin


class InventarioListCreateAPIView(ListCreateAPIView):
    """
    Se encarga de listar y crear productos del inventario, soporta los métodos:
    GET y POST
    """
    queryset = Inventario.objects.all()
    serializer_class = InventarioListRetrieveSerializer
    lookup_field = 'uuid'
    permission_classes = (IsAuthenticated,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ('codigo', 'nombre', 'categoria', 'descripcion')
    ordering = ('-created',)
    pagination_class = Paginacion

    def get_serializer_class(self):
        if self.request and self.request.method == 'POST':
            return InventarioCreateUpdateSerializer
        return InventarioListRetrieveSerializer

    def get_queryset(self):
        return Inventario.objects.all()

    def perform_create(self, serializer):
        serializer.save()


class InventarioRetrieveUpdateDestroyAPIView(ProtectedForeignKeyDeleteMixin, RetrieveUpdateDestroyAPIView):
    """
    Se encarga de visualizar, editar y borrar productos del inventario, soporta los métodos:
    GET, PUT y DELETE
    """
    queryset = Inventario.objects.all()
    serializer_class = InventarioListRetrieveSerializer
    lookup_field = 'uuid'
    permission_classes = (IsAuthenticated,)

    def get_serializer_class(self):
        if self.request and self.request.method == 'PUT':
            return InventarioCreateUpdateSerializer
        return InventarioListRetrieveSerializer

    def get_queryset(self):
        return Inventario.objects.all()
