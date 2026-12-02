from django.contrib import admin
from .models import Producto, LenteContacto, Liquido

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ["nombre_producto", "marca", "categoria", "precio", "activo"]
    list_filter = ["categoria", "activo"]

    # Solo lista los productos que no tienen sección propia
    def get_queryset(self, request):
        return super().get_queryset(request).exclude(
            categoria__in=[Producto.Categoria.LC, Producto.Categoria.LIQUIDO]
        )

    # En el desplegable, solo las categorías que se cargan desde acá
    def formfield_for_choice_field(self, db_field, request, **kwargs):
        if db_field.name == "categoria":
            permitidas = [Producto.Categoria.ESTUCHE, Producto.Categoria.OTRO]
            kwargs["choices"] = [(c.value, c.label) for c in permitidas]
        return super().formfield_for_choice_field(db_field, request, **kwargs)

@admin.register(LenteContacto)
class LenteContactoAdmin(admin.ModelAdmin):
    exclude = ["categoria"]
    list_display = ["nombre_producto", "marca", "tipo", "modalidad", "precio"]

@admin.register(Liquido)
class LiquidoAdmin(admin.ModelAdmin):
    exclude = ["categoria"]
    list_display = ["nombre_producto", "marca", "contenido_ml", "precio"]