# Laboratorio 01 — Simulador de agente comercial independiente

[Especialización](../README.md) · [Siguiente ➡](lab-02-sistema-de-comisiones-reproducible.md)

## 🎯 Objetivo

Simular un mes de trabajo de una agente comercial independiente que representa a tres proveedores, calcular su ingreso neto y su ingreso por hora, y decidir si la cartera de representaciones es sostenible.

## 📌 Contexto

Muchas personas entran a la intermediación por comisión sin haber calculado cuánto les queda. El simulador pone a una agente con tres representaciones frente a su estado de resultados mensual y la obliga a incluir lo que casi nadie cuenta: el tiempo que no se vende, el gasto que nadie reembolsa y la comisión que se devuelve cuando el cliente se va. La utilidad no es el número del mes sino la costumbre de calcularlo y de mirar cuánto depende del proveedor más grande.

## 🧰 Insumos

- Los datos del mes de Camila Rojas, agente ficticia de Ruta Andina SpA y de dos proveedores más (ver «Datos de práctica»).
- El módulo [comisiones.py](../../../../simulations/intermediacion/comisiones.py), que calcula comisiones, reversiones y bonos con las reglas del contrato.
- La [plantilla del plan del agente comercial](../../../../templates/intermediation/agente-comercial-plan.md) y la [lista de verificación del contrato de agencia](../../../../templates/intermediation/contrato-agencia-checklist.md).

## 🪜 Procedimiento

1. Lee la lista de verificación del contrato y marca qué cláusulas de cada proveedor están definidas: exclusividad, territorio, base de comisión, reversión, plazo y término
2. Calcula la comisión bruta de cada proveedor con su regla y súmalas
3. Resta la reversión de la venta cancelada dentro del plazo de garantía y obtén la comisión neta
4. Suma los gastos del mes que el contrato no reembolsa y calcula el resultado antes de impuestos
5. Divide el resultado por las horas trabajadas y compáralo con un sueldo de referencia que tú declares
6. Evalúa la concentración: qué porcentaje del ingreso depende de un solo proveedor y qué ocurriría si ese proveedor terminara la agencia
7. Completa el plan del agente con meta, cartera, riesgos de dependencia y decisión sobre la tercera representación

## 🗂️ Datos de práctica

Datos sintéticos del mes de Camila Rojas (agente independiente, ficticia). Ruta Andina SpA: 4 contratos anuales de 1.200.000 cada uno, comisión de 20 % del primer año (240.000 por contrato). Lubricantes Cordillera (ficticio): ventas del mes por 18.000.000, comisión de 4 %. Frenos del Sur (ficticio): ventas del mes por 9.500.000, comisión de 6 %. Un contrato de Ruta Andina se cancela a los 40 días; la regla de reversión es 100 % dentro de 60 días. Gastos no reembolsados: traslados 380.000, teléfono 60.000, muestras 120.000. Horas del mes: 150. Contrato con Ruta Andina: no exclusivo, territorio de la región metropolitana, término con aviso de 30 días.

## 📥 Entregable

Plan mensual del agente comercial con estado de resultados simulado, índice de concentración y decisión justificada sobre mantener, ampliar o reducir la cartera.

## 📏 Criterios de calidad

- Cada cifra del estado de resultados se reproduce con el módulo y coincide con el cálculo manual.
- La reversión se descuenta en el mes en que ocurre y se explica con la cláusula que la sostiene.
- El ingreso por hora incluye las horas no vendedoras, como traslados y administración.
- La decisión sobre la cartera discute concentración y término de agencia, no sólo el margen del mes.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Cada cifra del estado de resultados se reproduce con el módulo y coincide con el cálculo manual | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La reversión se descuenta en el mes en que ocurre y se explica con la cláusula que la sostiene | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El ingreso por hora incluye las horas no vendedoras, como traslados y administración | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La decisión sobre la cartera discute concentración y término de agencia, no sólo el margen del mes | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

La comisión bruta suma 960.000 (Ruta Andina, 4 contratos de 240.000), 720.000 (Cordillera, 4 % de 18.000.000) y 570.000 (Frenos del Sur, 6 % de 9.500.000): 2.250.000. Se revierte 240.000 por el contrato de Ruta Andina cancelado dentro de 60 días, de modo que la comisión neta es 2.010.000. Los gastos no reembolsados son 560.000 (traslados 380.000, teléfono 60.000, muestras 120.000) y el resultado antes de impuestos es 1.450.000. Con 150 horas, el ingreso es de unos 9.667 por hora. La concentración es de 43 % de la comisión bruta en Ruta Andina (960.000 de 2.250.000) y de 32 % en Cordillera, lo que sugiere sostener la cartera pero negociar un anticipo de comisión y una cláusula de aviso previo, porque una terminación sin aviso dejaría a la agente sin casi la mitad de su ingreso. La consulta sobre indemnización al término de la agencia se deriva al programa jurídico [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974).

## ⚠️ Errores habituales

- Olvidar la reversión del contrato cancelado y declarar una comisión que luego se devuelve.
- Dividir el ingreso por las horas de venta y no por todas las horas trabajadas.
- Medir la concentración sólo en el mes bueno y no con la comisión neta.
- Aceptar un contrato sin plazo de aviso para el término de la agencia.

## ➕ Extensión

Extensión: simula doce meses con una caída de 30 % en las ventas de Cordillera en el mes seis y mide cuántos meses podría sostener la agente sus gastos sin ese proveedor. Decide qué cláusula de aviso previo pedirías.

## 🔗 Clases que lo sostienen

[Clase 01](../clase-01-mapa-de-profesiones-comerciales-de-intermediacion.md), [Clase 02](../clase-02-representar-promover-recomendar-negociar-e-intermediar.md).
