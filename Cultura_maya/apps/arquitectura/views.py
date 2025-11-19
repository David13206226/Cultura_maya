from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import Estructura, Caracteristica


class EstructuraListView(View):
    def get(self, request):
        estructuras = Estructura.objects.all()
        tipos = Estructura._meta.get_field('tipo').choices
        context = {
            'estructuras': estructuras,
            'tipos': tipos,
        }
        return render(request, 'arquitectura/lista.html', context)


class EstructuraDetailView(View):
    def get(self, request, estructura_id):
        estructura = get_object_or_404(Estructura, id=estructura_id)
        caracteristicas = estructura.caracteristicas.all()
        context = {
            'estructura': estructura,
            'caracteristicas': caracteristicas,
        }
        return render(request, 'arquitectura/detalle.html', context)
