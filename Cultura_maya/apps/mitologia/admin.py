from django.contrib import admin
from .models import Deidad, Mito, Ritual


@admin.register(Deidad)
class DeidadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'dominio')
    search_fields = ('nombre', 'nombre_alternativo', 'dominio')
    list_filter = ('dominio',)


@admin.register(Mito)
class MitoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tema')
    search_fields = ('titulo', 'narrativa')
    list_filter = ('tema',)
    filter_horizontal = ('deidades_involucradas',)


@admin.register(Ritual)
class RitualAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'proposito', 'celebracion')
    search_fields = ('nombre', 'proposito', 'celebracion')
    filter_horizontal = ('deidades_honradas',)
