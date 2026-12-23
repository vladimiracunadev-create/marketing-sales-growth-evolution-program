# Laboratorio 03 — Análisis de rentabilidad de una representación

[⬅ Anterior](lab-02-sistema-de-comisiones-reproducible.md) · [Especialización](../README.md) · [Siguiente ➡](lab-04-crm-de-intermediacion-comercial.md)

## 🎯 Objetivo

Medir la rentabilidad anual de una representación de proveedor, por cliente y en total, incluyendo reversiones y el costo del tiempo, y decidir si se mantiene, se renegocia o se abandona.

## 📌 Contexto

La comisión bruta da una impresión de ingreso que casi nunca se parece al resultado. Esta práctica separa tres capas —ingreso, costo de servir y reversión— y las aplica por cliente, porque es ahí donde el promedio oculta lo que importa. El cliente grande puede ser el mejor y el más pequeño el que más cuesta, y sólo se sabe si se asigna el costo del tiempo.

## 🧰 Insumos

- El libro de la representación de Ruta Andina con el proveedor ficticio «Embalajes Cordillera»: comisiones, reversiones y gastos del año (ver «Datos de práctica»).
- El módulo [rentabilidad.py](../../../../simulations/intermediacion/rentabilidad.py), que calcula contribución por cliente y por canal.
- Una hoja con el costo de una hora de trabajo que tú definas y justifiques.

## 🪜 Procedimiento

1. Ordena los ingresos por comisión de cada cliente de la representación
2. Asigna a cada cliente el costo de atenderlo: horas dedicadas multiplicadas por el costo de la hora, más viajes y muestras directas
3. Calcula la contribución por cliente y su margen sobre la comisión
4. Aplica las reversiones del año al total y, si se pueden atribuir, al cliente que las originó
5. Calcula la contribución total y el margen sobre la comisión neta
6. Identifica el cliente que destruye valor y estima qué ocurre si se deja de atender, o si se atiende con un servicio de menor costo
7. Compara con una representación alternativa que tú propongas y decide si mantener, renegociar o abandonar

## 🗂️ Datos de práctica

Representación sintética con Embalajes Cordillera durante un año. Comisiones: cliente A 7.200.000, cliente B 4.800.000, cliente C 2.400.000 (total 14.400.000). Costos de atención: A 2.400.000, B 3.600.000, C 3.000.000 (total 9.000.000: horas 300 a 12.000 = 3.600.000, viajes 3.600.000 y muestras 1.800.000). Reversiones del año: 900.000. Alternativa de atención remota para el cliente C: costo anual de 1.200.000.

## 📥 Entregable

Informe de una página con la contribución por cliente, la contribución total, la sensibilidad a un cambio de comisión de ±2 puntos y una recomendación.

## 📏 Criterios de calidad

- El costo del tiempo está incluido y la hora tiene un valor declarado.
- La reversión no se oculta ni se promedia: aparece en el informe.
- La recomendación considera el efecto de dejar de atender al cliente deficitario sobre las ventas de los demás.
- La sensibilidad muestra al menos dos escenarios y la conclusión cambia o se mantiene con razones.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| El costo del tiempo está incluido y la hora tiene un valor declarado | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La reversión no se oculta ni se promedia: aparece en el informe | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La recomendación considera el efecto de dejar de atender al cliente deficitario sobre las ventas de los demás | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La sensibilidad muestra al menos dos escenarios y la conclusión cambia o se mantiene con razones | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Los ingresos por comisión suman 14.400.000: cliente A 7.200.000, B 4.800.000 y C 2.400.000. Los costos de atención son 2.400.000, 3.600.000 y 3.000.000, respectivamente, para un total de 9.000.000 entre horas (300 h a 12.000 la hora, 3.600.000), viajes (3.600.000) y muestras (1.800.000). La contribución por cliente es 4.800.000, 1.200.000 y -600.000, y su suma es 5.400.000. Al restar las reversiones de 900.000, la contribución total es 4.500.000, que equivale a 33,3 % de la comisión neta de 13.500.000. El cliente C es deficitario: dejarlo mejora el resultado en 600.000 si no arrastra ventas de los demás; la alternativa es pasarlo a un servicio remoto con costo de 1.200.000, lo que lo vuelve rentable en 1.200.000. Con una comisión menor en dos puntos, los ingresos bajan en proporción y la contribución cae por debajo de 3.000.000; esa es la señal de renegociar antes de abandonar.

## ⚠️ Errores habituales

- Omitir el costo de las horas propias porque no son un gasto en efectivo.
- Repartir los costos por partes iguales entre los clientes.
- Ignorar las reversiones o suponerlas iguales a cero.
- Abandonar al cliente deficitario sin revisar si sus compras arrastran ventas de otros.

## ➕ Extensión

Extensión: calcula la rentabilidad si el proveedor baja la comisión de 14 % a 12 % sobre las mismas ventas y define el punto mínimo de comisión por debajo del cual no convendría seguir.

## 🔗 Clases que lo sostienen

[Clase 03](../clase-03-contratos-de-agencia-mandato-y-comision-mercantil.md), [Clase 07](../clase-07-recurrencia-reversion-gastos-y-rentabilidad-por-canal.md).
