from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import Deidad, Mito, Ritual


class DeidadListView(View):
    def get(self, request):
        deidades = Deidad.objects.all()
        context = {
            'deidades': deidades,
        }
        return render(request, 'mitologia/deidades.html', context)


class DeidadDetailView(View):
    def get(self, request, deidad_id):
        deidad = get_object_or_404(Deidad, id=deidad_id)
        mitos = deidad.mitos.all()
        rituales = deidad.rituales.all()
        context = {
            'deidad': deidad,
            'mitos': mitos,
            'rituales': rituales,
        }
        return render(request, 'mitologia/detalle_deidad.html', context)


class MitoListView(View):
    def get(self, request):
        mitos = Mito.objects.all()
        temas = Mito._meta.get_field('tema').choices
        context = {
            'mitos': mitos,
            'temas': temas,
        }
        return render(request, 'mitologia/mitos.html', context)


class MitoDetailView(View):
    def get(self, request, mito_id):
        mito = get_object_or_404(Mito, id=mito_id)
        context = {
            'mito': mito,
        }
        return render(request, 'mitologia/detalle_mito.html', context)


class RitualListView(View):
    def get(self, request):
        rituales = Ritual.objects.all()
        context = {
            'rituales': rituales,
        }
        return render(request, 'mitologia/rituales.html', context)


class RitualDetailView(View):
    def get(self, request, ritual_id):
        ritual = get_object_or_404(Ritual, id=ritual_id)
        context = {
            'ritual': ritual,
        }
        return render(request, 'mitologia/detalle_ritual.html', context)
