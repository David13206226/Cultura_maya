#!/usr/bin/env python
"""
manage.py - Utilidad administrativa de Django para el proyecto Cultura Maya.

Uso:
    python manage.py <comando> [opciones]

Comandos comunes:
    runserver       - Inicia el servidor de desarrollo
    migrate         - Aplica las migraciones de la base de datos
    makemigrations  - Crea nuevas migraciones basadas en cambios en modelos
    shell           - Abre el shell interactivo de Python con Django
    createsuperuser - Crea un usuario administrador
    collectstatic   - Recoge archivos estáticos para producción
"""

import os
import sys


def main():
    """Ejecuta utilidades administrativas."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Cultura_maya.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se puede importar Django. ¿Está instalado y disponible en tu PYTHONPATH?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
