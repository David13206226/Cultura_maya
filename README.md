# Cultura Maya - Django Project

Un proyecto Django completo sobre la cultura maya que incluye:

## Características

- **Inicio**: Página principal con artículos destacados
- **Historia**: Información sobre períodos históricos (Preclásico, Clásico, Posclásico) y eventos
- **Lengua**: Idiomas mayas y diccionario de palabras
- **Arquitectura**: Estructuras arquitectónicas mayas con sus características
- **Mitología**: Deidades, mitos y rituales mayas

## Estructura del Proyecto

```
Cultura_maya/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── Cultura_maya/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── apps/
│   │   ├── inicio/
│   │   ├── historia/
│   │   ├── lengua/
│   │   ├── arquitectura/
│   │   └── mitologia/
│   ├── templates/
│   │   ├── base.html
│   │   ├── inicio/
│   │   ├── historia/
│   │   ├── lengua/
│   │   ├── arquitectura/
│   │   └── mitologia/
│   └── static/
│       ├── css/
│       ├── js/
│       └── img/
└── env/
```

## Instalación

1. Activar el entorno virtual:
```bash
env\Scripts\activate
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Aplicar migraciones:
```bash
python manage.py migrate
```

4. Crear un superusuario:
```bash
python manage.py createsuperuser
```

5. Ejecutar el servidor:
```bash
python manage.py runserver
```

6. Acceder a la aplicación:
- Página principal: http://localhost:8000/
- Admin: http://localhost:8000/admin/

## Apps Incluidas

### Inicio
- Artículos destacados
- Página principal

### Historia
- Períodos históricos
- Eventos históricos por período

### Lengua
- Idiomas mayas
- Diccionario de palabras
- Clasificación por categoría

### Arquitectura
- Estructuras arquitectónicas
- Características de cada estructura
- Clasificación por tipo

### Mitología
- Deidades mayas
- Mitos y narrativas
- Rituales y ceremonias

## Modelos de Base de Datos

Cada app tiene modelos específicos para gestionar su contenido:

- **Inicio**: Articulo
- **Historia**: Periodo, EventoHistorico
- **Lengua**: Idioma, Palabra
- **Arquitectura**: Estructura, Caracteristica
- **Mitología**: Deidad, Mito, Ritual

## Autor

Proyecto educativo sobre la Cultura Maya
