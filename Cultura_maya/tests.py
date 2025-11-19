"""
Tests para las aplicaciones del proyecto Cultura Maya.
Ejecutar con: python manage.py test
"""

from django.test import TestCase, Client
from django.urls import reverse
from Cultura_maya.apps.inicio.models import Articulo
from Cultura_maya.apps.historia.models import Periodo, EventoHistorico
from Cultura_maya.apps.lengua.models import Idioma, Palabra
from Cultura_maya.apps.arquitectura.models import Estructura
from Cultura_maya.apps.mitologia.models import Deidad, Mito


class InicioTests(TestCase):
    """Tests para la aplicación Inicio."""
    
    def setUp(self):
        self.client = Client()
        self.articulo = Articulo.objects.create(
            titulo="Test Article",
            contenido="Test content"
        )
    
    def test_inicio_view(self):
        """Test que la página de inicio carga correctamente."""
        response = self.client.get(reverse('inicio:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cultura Maya")


class HistoriaTests(TestCase):
    """Tests para la aplicación Historia."""
    
    def setUp(self):
        self.client = Client()
        self.periodo = Periodo.objects.create(
            nombre='clasico',
            descripcion='Test period',
            fecha_inicio=-300,
            fecha_fin=900
        )
    
    def test_historia_list_view(self):
        """Test que la lista de historia carga correctamente."""
        response = self.client.get(reverse('historia:lista'))
        self.assertEqual(response.status_code, 200)
    
    def test_periodo_detail_view(self):
        """Test que el detalle del período carga correctamente."""
        response = self.client.get(
            reverse('historia:detalle', args=[self.periodo.id])
        )
        self.assertEqual(response.status_code, 200)


class LenguaTests(TestCase):
    """Tests para la aplicación Lengua."""
    
    def setUp(self):
        self.client = Client()
        self.idioma = Idioma.objects.create(
            nombre="Yucateco",
            descripcion="Test language",
            regiones="Test region"
        )
    
    def test_idioma_list_view(self):
        """Test que la lista de idiomas carga correctamente."""
        response = self.client.get(reverse('lengua:idiomas'))
        self.assertEqual(response.status_code, 200)


class ArquitecturaTests(TestCase):
    """Tests para la aplicación Arquitectura."""
    
    def setUp(self):
        self.client = Client()
        self.estructura = Estructura.objects.create(
            nombre="Pirámide de Kukulkán",
            tipo='piramide',
            descripcion="Test structure",
            ubicacion="Test location",
            fecha_construccion=1100
        )
    
    def test_arquitectura_list_view(self):
        """Test que la lista de arquitectura carga correctamente."""
        response = self.client.get(reverse('arquitectura:lista'))
        self.assertEqual(response.status_code, 200)


class MitologiaTests(TestCase):
    """Tests para la aplicación Mitología."""
    
    def setUp(self):
        self.client = Client()
        self.deidad = Deidad.objects.create(
            nombre="Kukulkán",
            descripcion="Test deity",
            dominio="Test domain"
        )
    
    def test_deidad_list_view(self):
        """Test que la lista de deidades carga correctamente."""
        response = self.client.get(reverse('mitologia:deidades'))
        self.assertEqual(response.status_code, 200)
