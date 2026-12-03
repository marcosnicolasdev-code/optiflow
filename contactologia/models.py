from datetime import date
from django.core.exceptions import ValidationError
from django.db import models
from recetas.models import GraduacionOjo


class Adaptacion(models.Model):
    class Motivo(models.TextChoices):
        INICIAL="INICIAL", "Inicial"
        NUEVA_RECETA="NUEVA_RECETA", "Nueva Receta"
        CAMBIO_GRADUACION="CAMBIO_GRADUACION", "Cambio Graduación"
        CAMBIO_LENTE="CAMBIO_LENTE", "Cambio Lente"
        CAMBIO_PARAMETROS="CAMBIO_PARAMETROS", "Cambio Parametros"
        OTRO="OTRO", "Otro"

    motivo = models.CharField(max_length=20, choices=Motivo, default=Motivo.INICIAL)
    cliente = models.ForeignKey("clientes.Cliente", on_delete=models.PROTECT, related_name="adaptaciones")
    receta = models.ForeignKey("recetas.Receta", on_delete=models.PROTECT, null=True, blank=True, related_name="adaptaciones")
    fecha = models.DateField(default=date.today)
    proximo_control = models.DateField(null=True, blank=True)
    observaciones = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha", "-id"]
    
    def __str__(self):
        return f"{self.cliente} - {self.fecha}"

    def clean(self):
        super().clean()
        errores = {}

        if self.receta_id and self.cliente_id and self.receta.cliente_id != self.cliente_id:
            errores["receta"] = "La receta pertenece a otro cliente."

        if self.proximo_control and self.fecha and self.proximo_control < self.fecha:
            errores["proximo_control"]= "el próximo control no puede ser anterior a la adaptación."

        if errores:
            raise ValidationError(errores)


class Prueba(models.Model):
    class Resultado(models.TextChoices):
        PENDIENTE="PENDIENTE", "Pendiente"
        TOLERA="TOLERA", "Tolera"
        NO_TOLERA="NO_TOLERA", "No Tolera"

    adaptacion = models.ForeignKey(Adaptacion, on_delete=models.CASCADE, related_name="pruebas")
    fecha = models.DateField(default=date.today)
    resultado = models.CharField(max_length=10, choices=Resultado, default=Resultado.PENDIENTE)
    observaciones = models.TextField(blank=True)

    class Meta:
        ordering = ["fecha", "id"]

    def __str__(self):
        return f"Prueba {self.fecha} ({self.get_resultado_display()}) - {self.adaptacion}"

class PruebaOjo(GraduacionOjo):
    prueba = models.ForeignKey(Prueba, on_delete=models.CASCADE, related_name="ojos")
    lente = models.ForeignKey("catalogo.LenteContacto", on_delete=models.PROTECT, related_name="pruebas")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["prueba", "ojo"],
                name="prueba_ojo_unico",
            )
        ]

class ConclusionOjo(GraduacionOjo):
    adaptacion = models.ForeignKey(Adaptacion, on_delete=models.CASCADE, related_name="conclusiones")
    lente = models.ForeignKey("catalogo.LenteContacto", on_delete=models.PROTECT, related_name="conclusiones")
    curva_base = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    diametro = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)

    class Meta:
        constraints=[
            models.UniqueConstraint(fields=["adaptacion", "ojo"], name="conclusion_ojo_unica")
        ]
