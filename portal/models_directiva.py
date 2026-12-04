
from django.conf import settings
from django.db import models


class HistorialDirectiva(models.Model):
    class Accion(models.TextChoices):
        NOMBRAMIENTO = "NOMBRAMIENTO", "Nombramiento"
        CAMBIO = "CAMBIO", "Cambio de cargo"
        REVOCACION = "REVOCACION", "Revocación"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="historial_cargos_recibidos",
    )

    realizado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="historial_cargos_realizados",
    )

    accion = models.CharField(
        max_length=20,
        choices=Accion.choices,
    )

    rol_anterior = models.CharField(max_length=30)
    rol_nuevo = models.CharField(max_length=30)
    motivo = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]
        verbose_name = "Movimiento de directiva"
        verbose_name_plural = "Movimientos de directiva"

    def __str__(self):
        return (
            f"{self.usuario_id}: "
            f"{self.rol_anterior} → {self.rol_nuevo}"
        )
