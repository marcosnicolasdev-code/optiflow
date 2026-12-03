from django.contrib import admin
from .models import Adaptacion, Prueba, PruebaOjo, ConclusionOjo


class PruebaInline(admin.TabularInline):
    model = Prueba
    extra = 0
    show_change_link = True


class ConclusionOjoInline(admin.TabularInline):
    model = ConclusionOjo
    extra = 2


@admin.register(Adaptacion)
class AdaptacionAdmin(admin.ModelAdmin):
    list_display = ["cliente", "fecha", "motivo", "proximo_control"]
    inlines = [PruebaInline, ConclusionOjoInline]


class PruebaOjoInline(admin.TabularInline):
    model = PruebaOjo
    extra = 2


@admin.register(Prueba)
class PruebaAdmin(admin.ModelAdmin):
    list_display = ["adaptacion", "fecha", "resultado"]
    inlines = [PruebaOjoInline]
