from django.urls import path
from .views import IdiomaListView, IdiomaDetailView, DiccionarioView

app_name = 'lengua'

urlpatterns = [
    path('idiomas/', IdiomaListView.as_view(), name='idiomas'),
    path('idioma/<int:idioma_id>/', IdiomaDetailView.as_view(), name='detalle_idioma'),
    path('diccionario/', DiccionarioView.as_view(), name='diccionario'),
]
