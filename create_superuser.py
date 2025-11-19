#!/usr/bin/env python
"""Script para crear un superusuario admin."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Cultura_maya.settings')
django.setup()

from django.contrib.auth.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('✓ Superusuario creado: admin / admin123')
else:
    print('✓ Admin ya existe')
