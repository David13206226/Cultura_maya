from django.db import models


class Idioma(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    hablantes_estimados = models.IntegerField(blank=True, null=True)
    regiones = models.CharField(max_length=300, help_text="Regiones donde se habla")
    
    class Meta:
        verbose_name = 'Idioma'
        verbose_name_plural = 'Idiomas'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Palabra(models.Model):
    palabra_maya = models.CharField(max_length=100)
    significado = models.CharField(max_length=200)
    traduccion = models.CharField(max_length=200)
    pronunciacion = models.CharField(max_length=100, blank=True)
    idioma = models.ForeignKey(Idioma, on_delete=models.CASCADE, related_name='palabras')
    categoria = models.CharField(
        max_length=50,
        choices=[
            ('sustantivo', 'Sustantivo'),
            ('verbo', 'Verbo'),
            ('adjetivo', 'Adjetivo'),
            ('adverbio', 'Adverbio'),
            ('otro', 'Otro'),
        ],
        default='otro'
    )
    
    class Meta:
        verbose_name = 'Palabra'
        verbose_name_plural = 'Palabras'
        unique_together = ['palabra_maya', 'idioma']
    
    def __str__(self):
        return f"{self.palabra_maya} - {self.significado}"
