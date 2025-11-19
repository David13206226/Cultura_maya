from django.contrib import admin
from .models import Idioma, Palabra


@admin.register(Idioma)
class IdiomaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'hablantes_estimados', 'regiones')
    search_fields = ('nombre', 'regiones')
    list_filter = ('nombre',)


@admin.register(Palabra)
class PalabraAdmin(admin.ModelAdmin):
    list_display = ('palabra_maya', 'significado', 'traduccion', 'idioma', 'categoria')
    search_fields = ('palabra_maya', 'significado', 'traduccion')
    list_filter = ('idioma', 'categoria')
    raw_id_fields = ('idioma',)
