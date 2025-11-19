"""
Script para cargar datos iniciales en la base de datos.
Ejecutar con: python manage.py shell < load_data.py
"""

from Cultura_maya.apps.inicio.models import Articulo
from Cultura_maya.apps.historia.models import Periodo, EventoHistorico
from Cultura_maya.apps.lengua.models import Idioma, Palabra
from Cultura_maya.apps.arquitectura.models import Estructura, Caracteristica
from Cultura_maya.apps.mitologia.models import Deidad, Mito, Ritual

# Crear Artículos
articulo1 = Articulo.objects.create(
    titulo="La Civilización Maya",
    contenido="Los mayas fueron una de las civilizaciones más avanzadas de Mesoamérica, conocidos por su arquitectura, astronomía y escritura jeroglífica."
)

articulo2 = Articulo.objects.create(
    titulo="Logros Científicos Mayas",
    contenido="Los mayas desarrollaron un sistema numérico vigesimal y fueron expertos en astronomía, creando calendarios precisos."
)

# Crear Períodos
preclasico = Periodo.objects.create(
    nombre='preclasico',
    descripcion="Período de formación de la civilización maya con desarrollo agrícola.",
    fecha_inicio=-2000,
    fecha_fin=-300
)

clasico = Periodo.objects.create(
    nombre='clasico',
    descripcion="Apogeo de la civilización maya con grandes ciudades y avances culturales.",
    fecha_inicio=-300,
    fecha_fin=900
)

posclasico = Periodo.objects.create(
    nombre='posclasico',
    descripcion="Período de transformación y expansión con nuevos centros de poder.",
    fecha_inicio=900,
    fecha_fin=1521
)

# Crear Eventos Históricos
EventoHistorico.objects.create(
    titulo="Inicio de la Agricultura",
    descripcion="Transición del nomadismo a la vida sedentaria basada en el cultivo del maíz.",
    fecha=-2000,
    periodo=preclasico,
    ubicacion="Mesoamérica"
)

EventoHistorico.objects.create(
    titulo="Apogeo de Tikal",
    descripcion="Tikal se convierte en una de las ciudades más grandes y poderosas del mundo maya.",
    fecha=750,
    periodo=clasico,
    ubicacion="Petén, Guatemala"
)

# Crear Idiomas
yukateco = Idioma.objects.create(
    nombre="Yucateco",
    descripcion="Idioma maya hablado en la Península de Yucatán.",
    hablantes_estimados=750000,
    regiones="México (Yucatán, Quintana Roo, Campeche)"
)

kiche = Idioma.objects.create(
    nombre="K'iche'",
    descripcion="Uno de los idiomas mayas más hablados actualmente.",
    hablantes_estimados=1000000,
    regiones="Guatemala (Highlands)"
)

# Crear Palabras
Palabra.objects.create(
    palabra_maya="In",
    significado="Yo/Mío",
    traduccion="I/My",
    idioma=yukateco,
    categoria='pronombre'
)

Palabra.objects.create(
    palabra_maya="Kin",
    significado="Día",
    traduccion="Day",
    idioma=yukateco,
    categoria='sustantivo'
)

# Crear Estructuras
piramide_kukulkan = Estructura.objects.create(
    nombre="Pirámide de Kukulkán",
    tipo='piramide',
    descripcion="Templo dedicado a la serpiente emplumada Kukulkán, ubicado en Chichén Itzá.",
    ubicacion="Chichén Itzá, Yucatán, México",
    fecha_construccion=1100,
    altura=24.6,
    materiales="Piedra caliza"
)

Caracteristica.objects.create(
    nombre="Equinoccio",
    descripcion="En los equinoccios de primavera y otoño se forma la sombra de una serpiente en los escalones.",
    estructura=piramide_kukulkan
)

# Crear Deidades
kukulkan = Deidad.objects.create(
    nombre="Kukulkán",
    nombre_alternativo="Serpiente Emplumada",
    descripcion="Dios del viento, la lluvia y la fertilidad. Representaba la unión del cielo (pájaro) y la tierra (serpiente).",
    dominio="Viento, lluvia y fertilidad",
    iconografia="Una serpiente con plumas de quetzal"
)

chaac = Deidad.objects.create(
    nombre="Chaac",
    descripcion="Dios de la lluvia y el agua. Representado con colmillos y trompa.",
    dominio="Lluvia y agua",
    iconografia="Rostro con colmillos y trompa"
)

# Crear Mitos
mito_creacion = Mito.objects.create(
    titulo="La Creación del Mundo",
    narrativa="Los dioses crearon el mundo a través de varios intentos. Primero crearon a los hombres de barro, luego de madera, hasta finalmente crearlos de maíz.",
    tema='creacion'
)
mito_creacion.deidades_involucradas.add(kukulkan, chaac)

# Crear Rituales
ritual_lluvia = Ritual.objects.create(
    nombre="Ritual de la Lluvia",
    proposito="Atraer la lluvia durante la época de sequía para asegurar buenas cosechas.",
    celebracion="Inicio de la estación seca",
    prácticas="Se realizaban ofrendas y danzas en honor a Chaac"
)
ritual_lluvia.deidades_honradas.add(chaac)

print("✓ Datos iniciales cargados exitosamente")
