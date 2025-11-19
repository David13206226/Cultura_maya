# Configuración del proyecto Cultura Maya

Este archivo contiene instrucciones para la ejecución del proyecto.

## Primeros pasos

1. **Activar el entorno virtual (env)**
   ```
   env\Scripts\activate
   ```

2. **Instalar todas las dependencias**
   ```
   pip install -r requirements.txt
   ```

3. **Aplicar las migraciones de la base de datos**
   ```
   python manage.py migrate
   ```

4. **Crear un usuario administrador**
   ```
   python manage.py createsuperuser
   ```

5. **Ejecutar el servidor de desarrollo**
   ```
   python manage.py runserver
   ```

6. **Abrir el navegador**
   - Página principal: http://localhost:8000/
   - Panel de administración: http://localhost:8000/admin/

## Módulos principales

- **Inicio** (`/`): Página de inicio con artículos destacados
- **Historia** (`/historia/`): Períodos e eventos históricos
- **Lengua** (`/lengua/`): Idiomas y diccionario maya
- **Arquitectura** (`/arquitectura/`): Estructuras y características
- **Mitología** (`/mitologia/`): Deidades, mitos y rituales

## Panel de administración

Desde el panel de administración (`/admin/`) puedes:
- Crear, editar y eliminar contenido
- Gestionar usuarios
- Ver estadísticas

## Nota de desarrollo

Para desarrollar nuevas funcionalidades:
1. Crear nuevas vistas en `views.py` de la app
2. Registrar las nuevas URLs en `urls.py`
3. Crear plantillas HTML correspondientes en `templates/`
4. Agregar estilos CSS en `static/css/style.css`
