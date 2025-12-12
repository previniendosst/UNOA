from django.urls import path

from .views import (
    InventarioListCreateAPIView,
    InventarioRetrieveUpdateDestroyAPIView,
)

urlpatterns = [
    path('inventario/', InventarioListCreateAPIView.as_view(), name='core-inventario-api'),
    path('inventario/<uuid:uuid>/', InventarioRetrieveUpdateDestroyAPIView.as_view(), name='core-inventario-detail-api'),
]
