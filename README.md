# PlaniFly

Sistema de planificacion y reservas de viajes turisticos desarrollado con Django para el Taller #4.

## Modulos principales

- Clientes: registro, consulta, edicion y eliminacion de clientes.
- Paquetes turisticos: administracion de destinos, fechas, precio y cupos.
- Reservas: registro de reservas asociando clientes con paquetes.
- Core: dashboard, login y vistas generales.

## Frontend integrado

El diseno entregado en el proyecto estatico de PlaniFly fue integrado al sistema Django:

- `static/planifly-ui/css/style.css`: CSS compilado del frontend original con Tailwind.
- `static/planifly-ui/css/django.css`: ajustes para formularios y componentes Django.
- `static/planifly-ui/js/django.js`: interacciones seguras para tema, menu movil y login demo.
- `templates/`: plantillas dinamicas conectadas a modelos, vistas y formularios reales.

El archivo JavaScript original del frontend no se usa directamente porque simulaba formularios y evitaba que los datos se guardaran en la base.

## Requisitos

- Python 3.12
- Django
- PyMySQL para la fase MySQL

## Ejecutar con SQLite

```powershell
cd C:\Users\Cesar\Desktop\Taller04-PlaniFly
.\.venv\Scripts\activate
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Credenciales demo:

- Usuario: `admin`
- Contrasena: `admin123`

Abrir:

```text
http://127.0.0.1:8000/
```

API REST de solo lectura:

```text
http://127.0.0.1:8000/api/clientes/
http://127.0.0.1:8000/api/paquetes/
http://127.0.0.1:8000/api/reservas/
```

Cada colección también permite consultar un registro por su identificador, por ejemplo
`http://127.0.0.1:8000/api/paquetes/1/`.

## Ejecutar con MySQL

Crear primero la base de datos en MySQL:

```sql
CREATE DATABASE planifly_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Configurar variables de entorno en PowerShell:

```powershell
$env:PLANIFLY_DB_ENGINE="mysql"
$env:PLANIFLY_DB_NAME="planifly_db"
$env:PLANIFLY_DB_USER="root"
$env:PLANIFLY_DB_PASSWORD="TU_PASSWORD"
$env:PLANIFLY_DB_HOST="127.0.0.1"
$env:PLANIFLY_DB_PORT="3306"
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Para volver a SQLite:

```powershell
$env:PLANIFLY_DB_ENGINE="sqlite"
```

## Variables para un dominio publico

Antes de iniciar el proyecto en el servidor, configure el dominio asignado (sin ruta):

```powershell
$env:PLANIFLY_ALLOWED_HOSTS="usuario.alwaysdata.net"
$env:PLANIFLY_DEBUG="false"
$env:PLANIFLY_SECRET_KEY="una-clave-larga-y-aleatoria"
$env:PLANIFLY_CORS_ALLOWED_ORIGINS="https://dominio-consumidor.example"
$env:PLANIFLY_CSRF_TRUSTED_ORIGINS="https://usuario.alwaysdata.net"
```

`PLANIFLY_CORS_ALLOWED_ORIGINS` puede dejarse vacío hasta conocer el dominio exacto de la
página consumidora. Si hay más de un dominio, sepárelos con comas.

Los archivos estáticos están preparados para WhiteNoise. En el servidor ejecute
`python manage.py collectstatic --noinput` después de instalar las dependencias.

## Mejora adicional

El sistema incluye login de administrador y dashboard con indicadores: clientes, paquetes, reservas, pendientes e ingresos confirmados.
