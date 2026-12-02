from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError

class Producto(models.Model):
    class Categoria(models.TextChoices):
        LC="LC", "Lente de contacto"
        LIQUIDO= "LIQUIDO", "Liquido"
        ESTUCHE= "ESTUCHE", "Estuche"
        OTRO= "OTRO", "Otro"

    categoria = models.CharField(max_length=50, choices=Categoria)    
    nombre_producto = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    activo = models.BooleanField(default=True)


    def __str__(self):
        return f"{self.marca} {self.nombre_producto}"

    def clean(self):
        super().clean()
        especiales = {
            self.Categoria.LC: "Lentes de contacto",
            self.Categoria.LIQUIDO: "Líquidos"
        }
        if type(self) is Producto and self.categoria in especiales:
            raise ValidationError(
                {"categoria": f"Cargalo desde la sección {especiales[self.categoria]}."}
            )

class LenteContacto(Producto):
    class Tipo(models.TextChoices):
        ESFERICA="ESFERICA", "Esferica"
        TORICA="TORICA", "Torica"
        MULTIFOCAL="MULTIFOCAL", "Multifocal"

    class Modalidad(models.TextChoices):
        DIARIA="DIARIA", "Diaria"
        QUINCENAL="QUINCENAL", "Quincenal"
        MENSUAL="MENSUAL", "Mensual"
        ANUAL="ANUAL", "Anual"

    tipo = models.CharField(max_length=50, choices=Tipo)
    modalidad = models.CharField(max_length=50, choices=Modalidad)
    unidades_por_caja = models.PositiveSmallIntegerField()

    def save(self, *args, **kwargs):
        self.categoria = Producto.Categoria.LC
        super().save(*args, **kwargs)

class Liquido(Producto):
    contenido_ml = models.PositiveSmallIntegerField(
        "contenido (ml)", validators=[MinValueValidator]
    )

    def save(self, *args, **kwargs):
            self.categoria = Producto.Categoria.LIQUIDO
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{super().__str__()} {self.contenido_ml} ml"