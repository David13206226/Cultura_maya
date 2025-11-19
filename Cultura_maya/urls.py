"""
Configuración de URLs para el proyecto Cultura_maya.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Cultura_maya.apps.inicio.urls')),
    path('historia/', include('Cultura_maya.apps.historia.urls')),
    path('lengua/', include('Cultura_maya.apps.lengua.urls')),
    path('arquitectura/', include('Cultura_maya.apps.arquitectura.urls')),
    path('mitologia/', include('Cultura_maya.apps.mitologia.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
