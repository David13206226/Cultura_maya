from django.urls import path
from .views import EstructuraListView, EstructuraDetailView

app_name = 'arquitectura'

urlpatterns = [
    path('', EstructuraListView.as_view(), name='lista'),
    path('estructura/<int:estructura_id>/', EstructuraDetailView.as_view(), name='detalle'),
]
