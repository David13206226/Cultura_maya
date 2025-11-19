from django.urls import path
from .views import (
    DeidadListView, DeidadDetailView, 
    MitoListView, MitoDetailView,
    RitualListView, RitualDetailView
)

app_name = 'mitologia'

urlpatterns = [
    path('deidades/', DeidadListView.as_view(), name='deidades'),
    path('deidad/<int:deidad_id>/', DeidadDetailView.as_view(), name='detalle_deidad'),
    path('mitos/', MitoListView.as_view(), name='mitos'),
    path('mito/<int:mito_id>/', MitoDetailView.as_view(), name='detalle_mito'),
    path('rituales/', RitualListView.as_view(), name='rituales'),
    path('ritual/<int:ritual_id>/', RitualDetailView.as_view(), name='detalle_ritual'),
]
