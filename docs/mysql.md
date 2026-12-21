# Migracion de SQLite a MySQL

## Fase 1: SQLite

Django usa SQLite por defecto cuando `PLANIFLY_DB_ENGINE` tiene el valor `sqlite` o no esta definido.

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Fase 2: MySQL

Crear la base:

```sql
CREATE DATABASE planifly_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Activar configuracion MySQL:

```powershell
$env:PLANIFLY_DB_ENGINE="mysql"
$env:PLANIFLY_DB_NAME="planifly_db"
$env:PLANIFLY_DB_USER="root"
$env:PLANIFLY_DB_PASSWORD="TU_PASSWORD"
$env:PLANIFLY_DB_HOST="127.0.0.1"
$env:PLANIFLY_DB_PORT="3306"
```

Ejecutar migraciones en MySQL:

```powershell
python manage.py migrate
python manage.py seed_demo
```

La configuracion se encuentra en `planifly/settings.py`.
