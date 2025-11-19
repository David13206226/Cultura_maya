from django.contrib import admin
from .models import Estructura, Caracteristica


class CaracteristicaInline(admin.TabularInline):
    model = Caracteristica
    extra = 1


@admin.register(Estructura)
class EstructuraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'ubicacion', 'fecha_construccion', 'altura')
    search_fields = ('nombre', 'ubicacion', 'descripcion')
    list_filter = ('tipo', 'fecha_construccion')
    inlines = [CaracteristicaInline]


@admin.register(Caracteristica)
class CaracteristicaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'estructura')
    search_fields = ('nombre', 'estructura__nombre')
    raw_id_fields = ('estructura',)
