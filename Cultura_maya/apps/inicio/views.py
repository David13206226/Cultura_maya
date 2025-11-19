from django.views import View
from django.shortcuts import render
from .models import Articulo


class InicioView(View):
    def get(self, request):
        articulos = Articulo.objects.all()[:5]
        context = {
            'articulos': articulos,
        }
        return render(request, 'inicio/index.html', context)
