from django.db import models


class Estructura(models.Model):
    TIPOS_ESTRUCTURA = [
        ('templo', 'Templo'),
        ('piramide', 'Pirámide'),
        ('palacio', 'Palacio'),
        ('juego_pelota', 'Juego de Pelota'),
        ('observatorio', 'Observatorio'),
        ('sacbe', 'Sacbé (Calzada)'),
        ('otro', 'Otro'),
    ]
    
    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=50, choices=TIPOS_ESTRUCTURA)
    descripcion = models.TextField()
    ubicacion = models.CharField(max_length=300)
    fecha_construccion = models.IntegerField(help_text="Año aproximado (a.C. o d.C.)")
    altura = models.FloatField(blank=True, null=True, help_text="Altura en metros")
    materiales = models.CharField(max_length=300, blank=True)
    
    class Meta:
        verbose_name = 'Estructura'
        verbose_name_plural = 'Estructuras'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Caracteristica(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    estructura = models.ForeignKey(Estructura, on_delete=models.CASCADE, related_name='caracteristicas')
    
    class Meta:
        verbose_name = 'Característica'
        verbose_name_plural = 'Características'
    
    def __str__(self):
        return f"{self.nombre} - {self.estructura.nombre}"
