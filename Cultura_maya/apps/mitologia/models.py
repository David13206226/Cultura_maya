from django.db import models


class Deidad(models.Model):
    nombre = models.CharField(max_length=200)
    nombre_alternativo = models.CharField(max_length=200, blank=True)
    descripcion = models.TextField()
    dominio = models.CharField(max_length=200, help_text="Ámbito o dominio de la deidad")
    iconografia = models.TextField(blank=True, help_text="Representación simbólica")
    
    class Meta:
        verbose_name = 'Deidad'
        verbose_name_plural = 'Deidades'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Mito(models.Model):
    titulo = models.CharField(max_length=300)
    narrativa = models.TextField()
    deidades_involucradas = models.ManyToManyField(Deidad, related_name='mitos')
    tema = models.CharField(
        max_length=100,
        choices=[
            ('creacion', 'Creación'),
            ('diluvio', 'Diluvio'),
            ('inframundo', 'Inframundo'),
            ('agricola', 'Agrícola'),
            ('heroico', 'Heroico'),
            ('otro', 'Otro'),
        ],
        default='otro'
    )
    
    class Meta:
        verbose_name = 'Mito'
        verbose_name_plural = 'Mitos'
        ordering = ['titulo']
    
    def __str__(self):
        return self.titulo


class Ritual(models.Model):
    nombre = models.CharField(max_length=200)
    proposito = models.TextField()
    celebracion = models.CharField(max_length=300, help_text="Cuándo se celebraba")
    deidades_honradas = models.ManyToManyField(Deidad, related_name='rituales')
    prácticas = models.TextField(blank=True)
    
    class Meta:
        verbose_name = 'Ritual'
        verbose_name_plural = 'Rituales'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre
