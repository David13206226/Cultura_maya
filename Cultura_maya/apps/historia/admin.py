from django.contrib import admin
from .models import Periodo, EventoHistorico


@admin.register(Periodo)
class PeriodoAdmin(admin.ModelAdmin):
    list_display = ('get_nombre_display', 'fecha_inicio', 'fecha_fin')
    list_filter = ('nombre',)


@admin.register(EventoHistorico)
class EventoHistoricoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'periodo', 'ubicacion')
    search_fields = ('titulo', 'descripcion', 'ubicacion')
    list_filter = ('periodo', 'fecha')
    raw_id_fields = ('periodo',)
