"""
WSGI config para proyecto Cultura_maya.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Cultura_maya.settings')

application = get_wsgi_application()
