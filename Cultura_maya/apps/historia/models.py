from django.db import models


class Periodo(models.Model):
    PERIODOS_CHOICES = [
        ('preclasico', 'Período Preclásico'),
        ('clasico', 'Período Clásico'),
        ('posclasico', 'Período Posclásico'),
    ]
    
    nombre = models.CharField(max_length=100, choices=PERIODOS_CHOICES, unique=True)
    descripcion = models.TextField()
    fecha_inicio = models.IntegerField(help_text="Año de inicio (a.C.)")
    fecha_fin = models.IntegerField(help_text="Año de fin (a.C. o d.C.)")
    
    class Meta:
        verbose_name = 'Período'
        verbose_name_plural = 'Períodos'
        ordering = ['fecha_inicio']
    
    def __str__(self):
        return self.get_nombre_display()


class EventoHistorico(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha = models.IntegerField(help_text="Año del evento")
    periodo = models.ForeignKey(Periodo, on_delete=models.CASCADE, related_name='eventos')
    ubicacion = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name = 'Evento Histórico'
        verbose_name_plural = 'Eventos Históricos'
        ordering = ['-fecha']
    
    def __str__(self):
        return self.titulo
