# Uso de IA como apoyo

## 2.1 Solicitud realizada

Tema: Sistema de planificacion y reservas de viajes turisticos llamado PlaniFly.

Se solicito una propuesta de alcance minimo para un sistema Django con al menos tres modulos, CRUD completo, modelos, rutas, plantillas, base de datos SQLite y migracion posterior a MySQL.

## Propuesta de alcance

El sistema permite administrar clientes, paquetes turisticos y reservas. El administrador puede iniciar sesion, registrar clientes, crear paquetes con destino, fechas, precio y cupos, y generar reservas asociando un cliente con un paquete disponible.

## Desarrollo minimo aceptable

- Proyecto Django configurado.
- Apps `clientes`, `paquetes`, `reservas` y `core`.
- Modelos con relaciones entre cliente, paquete y reserva.
- CRUD completo para los tres modulos principales.
- Administracion de Django funcional.
- Plantillas con Bootstrap.
- Base SQLite inicial.
- Configuracion preparada para MySQL.
- Login y dashboard como mejora adicional.

## 2.2 Apreciacion personal

La propuesta es util porque divide el sistema en modulos claros y relacionados con el tema real del proyecto. Tambien es correcta porque cumple con los requisitos tecnicos del taller: modelos, migraciones, admin, rutas, plantillas y CRUD.

Lo que podria considerarse exagerado seria agregar funciones demasiado avanzadas como pagos en linea, notificaciones automaticas o integracion con aerolineas, porque aumentarian la complejidad y no son necesarias para el alcance del taller.

El ajuste principal es mantener el sistema enfocado en una agencia turistica basica: clientes, paquetes y reservas. Como mejora adicional se usa login y dashboard, porque son funciones reales, justificables y alcanzables para el nivel del taller.
