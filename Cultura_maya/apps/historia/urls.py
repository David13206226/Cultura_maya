from django.urls import path
from .views import HistoriaListView, PeriodoDetailView

app_name = 'historia'

urlpatterns = [
    path('', HistoriaListView.as_view(), name='lista'),
    path('periodo/<int:periodo_id>/', PeriodoDetailView.as_view(), name='detalle'),
]
