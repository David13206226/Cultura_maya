from django.contrib import admin
from .models import Articulo


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_creacion', 'fecha_actualizacion')
    search_fields = ('titulo', 'contenido')
    list_filter = ('fecha_creacion',)
