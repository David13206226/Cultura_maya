# 🏛️ Guía de Inicio Rápido - Cultura Maya

## 1️⃣ Activar el entorno virtual

```bash
# En Windows (PowerShell)
.\env\Scripts\Activate.ps1

# En Windows (CMD)
env\Scripts\activate.bat

# En Linux/Mac
source env/bin/activate
```

## 2️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

## 3️⃣ Preparar la base de datos

```bash
# Crear las migraciones
python manage.py makemigrations

# Aplicar las migraciones
python manage.py migrate
```

## 4️⃣ Crear usuario administrativo

```bash
python manage.py createsuperuser
```

Ingresa:
- **Username**: admin (o tu preferencia)
- **Email**: admin@example.com (o tu correo)
- **Password**: tu_contraseña

## 5️⃣ Cargar datos de ejemplo (opcional)

```bash
python manage.py shell < load_initial_data.py
```

## 6️⃣ Iniciar el servidor

```bash
python manage.py runserver
```

El servidor estará en: **http://localhost:8000**

## 📍 URLs principales

| Sección | URL |
|---------|-----|
| 🏠 Inicio | http://localhost:8000/ |
| 📚 Historia | http://localhost:8000/historia/ |
| 🗣️ Lengua | http://localhost:8000/lengua/idiomas/ |
| 🏛️ Arquitectura | http://localhost:8000/arquitectura/ |
| ⛩️ Mitología | http://localhost:8000/mitologia/deidades/ |
| 🔧 Admin | http://localhost:8000/admin/ |

## 📝 Estructura del Proyecto

```
Cultura_maya/
├── Cultura_maya/                    # Configuración principal
│   ├── settings.py                 # Configuración de Django
│   ├── urls.py                     # URLs del proyecto
│   ├── wsgi.py                     # Configuración WSGI
│   ├── apps/                       # Aplicaciones
│   │   ├── inicio/                # Página principal
│   │   ├── historia/              # Períodos históricos
│   │   ├── lengua/                # Idiomas y diccionario
│   │   ├── arquitectura/          # Estructuras arquitectónicas
│   │   └── mitologia/             # Deidades, mitos y rituales
│   ├── templates/                 # Plantillas HTML
│   └── static/                    # Archivos estáticos
│       ├── css/style.css          # Estilos
│       ├── js/script.js           # JavaScripts
│       └── img/                   # Imágenes
├── manage.py                      # Utilidad de Django
├── requirements.txt               # Dependencias
└── db.sqlite3                     # Base de datos
```

## 🛠️ Comandos útiles

```bash
# Crear migraciones después de cambiar modelos
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Abrir la consola de Django
python manage.py shell

# Crear un superusuario
python manage.py createsuperuser

# Ejecutar pruebas
python manage.py test

# Recolectar archivos estáticos
python manage.py collectstatic
```

## 📚 Apps instaladas

1. **Inicio** - Página principal con artículos destacados
2. **Historia** - Períodos históricos y eventos
3. **Lengua** - Idiomas mayas y diccionario
4. **Arquitectura** - Estructuras arquitectónicas
5. **Mitología** - Deidades, mitos y rituales

## 💾 Modelos disponibles

### Inicio
- `Articulo` - Artículos de la página principal

### Historia
- `Periodo` - Períodos históricos
- `EventoHistorico` - Eventos por período

### Lengua
- `Idioma` - Idiomas mayas
- `Palabra` - Palabras del diccionario

### Arquitectura
- `Estructura` - Estructuras arquitectónicas
- `Caracteristica` - Características de estructuras

### Mitología
- `Deidad` - Deidades mayas
- `Mito` - Mitos y narrativas
- `Ritual` - Rituales y ceremonias

## 🔒 Notas de seguridad

- La `SECRET_KEY` en `settings.py` es insegura. Cambiarla en producción.
- `DEBUG = True` debe ser `False` en producción.
- Usar variables de entorno para configuración sensible.

## 📞 Soporte

Consulta `SETUP.md` para instrucciones detalladas de instalación.
Consulta `README.md` para más información sobre el proyecto.
