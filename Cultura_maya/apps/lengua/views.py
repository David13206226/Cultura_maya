from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import Idioma, Palabra


class IdiomaListView(View):
    def get(self, request):
        idiomas = Idioma.objects.all()
        context = {
            'idiomas': idiomas,
        }
        return render(request, 'lengua/idiomas.html', context)


class IdiomaDetailView(View):
    def get(self, request, idioma_id):
        idioma = get_object_or_404(Idioma, id=idioma_id)
        palabras = idioma.palabras.all()
        context = {
            'idioma': idioma,
            'palabras': palabras,
        }
        return render(request, 'lengua/detalle_idioma.html', context)


class DiccionarioView(View):
    def get(self, request):
        palabras = Palabra.objects.all()
        categorias = Palabra._meta.get_field('categoria').choices
        context = {
            'palabras': palabras,
            'categorias': categorias,
        }
        return render(request, 'lengua/diccionario.html', context)
