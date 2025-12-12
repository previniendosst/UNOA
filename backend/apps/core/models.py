import uuid
from django.db import models
from model_utils.models import TimeStampedModel


class Inventario(TimeStampedModel):
    """
    Representa un producto en el inventario
    """
    ESTADO_ACTIVO = 'AC'
    ESTADO_INACTIVO = 'IN'
    ESTADOS = (
        (ESTADO_ACTIVO, 'Activo'),
        (ESTADO_INACTIVO, 'Inactivo'),
    )
    
    uuid = models.UUIDField(
        db_index=True,
        default=uuid.uuid4,
        editable=False,
        unique=True
    )
    codigo = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='código'
    )
    nombre = models.CharField(
        max_length=255,
        verbose_name='nombre'
    )
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name='descripción'
    )
    cantidad = models.IntegerField(
        default=0,
        verbose_name='cantidad'
    )
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='precio unitario'
    )
    categoria = models.CharField(
        max_length=255,
        verbose_name='categoría'
    )
    estado = models.CharField(
        choices=ESTADOS,
        default=ESTADO_ACTIVO,
        max_length=2,
        verbose_name='estado'
    )

    class Meta:
        app_label = 'core'
        verbose_name = 'inventario'
        verbose_name_plural = 'inventarios'
        ordering = ['-created']
        default_permissions = ()

    def __str__(self):
        """
        Retorna la representación de la instancia del modelo
        """
        return f"{self.codigo} - {self.nombre}"

    @property
    def valor_total(self):
        """
        Calcula el valor total (cantidad * precio_unitario)
        """
        return self.cantidad * self.precio_unitario
