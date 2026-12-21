# Modelo ER propuesto

## Entidades

### Cliente

- id
- cedula
- nombres
- apellidos
- email
- telefono
- ciudad
- fecha_registro
- activo

### PaqueteTuristico

- id
- nombre
- destino
- pais
- tipo
- descripcion
- fecha_salida
- fecha_retorno
- precio
- cupos_totales
- activo
- imagen_url
- creado_en

### Reserva

- id
- cliente_id
- paquete_id
- cantidad_personas
- estado
- total
- observaciones
- fecha_reserva

## Relaciones

- Un cliente puede tener muchas reservas.
- Un paquete turistico puede tener muchas reservas.
- Una reserva pertenece a un cliente y a un paquete turistico.

## Reglas de negocio

- La fecha de retorno del paquete no puede ser anterior a la fecha de salida.
- El precio y los cupos del paquete deben ser mayores que cero.
- La reserva calcula automaticamente el total: precio del paquete por cantidad de personas.
- Una reserva no cancelada no puede superar los cupos disponibles del paquete.
