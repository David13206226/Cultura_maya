from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import Periodo, EventoHistorico


class HistoriaListView(View):
    def get(self, request):
        periodos = Periodo.objects.all()
        context = {
            'periodos': periodos,
        }
        return render(request, 'historia/lista.html', context)


class PeriodoDetailView(View):
    def get(self, request, periodo_id):
        periodo = get_object_or_404(Periodo, id=periodo_id)
        eventos = periodo.eventos.all()
        context = {
            'periodo': periodo,
            'eventos': eventos,
        }
        return render(request, 'historia/detalle.html', context)
