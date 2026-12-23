# Laboratorio 02 — Sistema de comisiones reproducible

[⬅ Anterior](lab-01-simulador-de-agente-comercial-independiente.md) · [Especialización](../README.md) · [Siguiente ➡](lab-03-analisis-de-rentabilidad-de-una-representacion.md)

## 🎯 Objetivo

Construir un sistema de comisiones escalonadas con reversiones, recurrencia y bonos cuyas reglas viven en un archivo y cuyos cálculos se pueden reproducir, auditar y explicar a quien los recibe.

## 📌 Contexto

Un sistema de comisiones sólo es justo si quien lo recibe puede reproducirlo. El laboratorio obliga a escribir las reglas en un archivo, a calcularlas dos veces y a probar los bordes, que es donde se producen las disputas. La experiencia de las áreas comerciales es que las discusiones sobre comisiones rara vez tratan del porcentaje: tratan de la base, del momento en que se devenga y de qué ocurre con las devoluciones.

## 🧰 Insumos

- El archivo [comisiones-reglas.csv](../../../../templates/intermediation/comisiones-reglas.csv) con tramos, tasas, tasa de renovación, regla de reversión y condiciones del bono.
- El módulo [comisiones.py](../../../../simulations/intermediacion/comisiones.py) y sus pruebas, que sirven de referencia de comportamiento.
- Las ventas sintéticas del mes de un representante de Ruta Andina (ver «Datos de práctica»).

## 🪜 Procedimiento

1. Lee las reglas del archivo y reescríbelas en una frase cada una, sin ambigüedad sobre qué base se comisiona
2. Calcula a mano la comisión escalonada marginal del mes y la comisión que resultaría si la tasa del tramo más alto se aplicara a todo el volumen
3. Calcula la comisión de renovación sobre la facturación recurrente
4. Aplica la reversión de una devolución descontándola desde el tramo más alto hacia abajo
5. Aplica la condición del bono y obtén la comisión total
6. Ejecuta el módulo con las mismas entradas y verifica que coincide al peso
7. Prueba tres casos de borde —ventas en el límite exacto de un tramo, ventas cero y devolución mayor que las ventas— y documenta qué debe ocurrir en cada uno
8. Redacta la explicación de una página que recibiría el representante, con el desglose y las reglas, sin jerga

## 🗂️ Datos de práctica

Reglas sintéticas del archivo comisiones-reglas.csv: tramos marginales de 3 % hasta 10.000.000, 4 % entre 10.000.000 y 20.000.000 y 5 % sobre 20.000.000; comisión de renovación de 2 % sobre facturación recurrente; reversión de devoluciones descontada desde el tramo más alto; bono de 100.000 si las ventas netas del mes son de al menos 24.000.000. Mes de práctica: ventas brutas 26.000.000, facturación recurrente 12.000.000, devolución 1.500.000. Casos de borde: ventas de 10.000.000 exactos, ventas de cero con 12.000.000 recurrentes y devolución de 3.000.000 con ventas de 2.000.000.

## 📥 Entregable

Archivo de reglas versionado, tabla de cálculo del mes con desglose, tres pruebas de borde y explicación de una página para el representante.

## 📏 Criterios de calidad

- El cálculo manual y el del módulo coinciden y la diferencia, si existe, tiene una causa documentada.
- La reversión no genera una comisión negativa injustificada ni deja de descontarse.
- Las reglas distinguen tasa marginal y tasa sobre el total, y el documento dice cuál se usa.
- La explicación al representante muestra el desglose completo y un contacto para impugnar.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| El cálculo manual y el del módulo coinciden y la diferencia, si existe, tiene una causa documentada | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La reversión no genera una comisión negativa injustificada ni deja de descontarse | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| Las reglas distinguen tasa marginal y tasa sobre el total, y el documento dice cuál se usa | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La explicación al representante muestra el desglose completo y un contacto para impugnar | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Con ventas de 26.000.000 y los tramos 3 % hasta 10.000.000, 4 % entre 10 y 20 millones y 5 % sobre 20 millones, la comisión marginal es 300.000 + 400.000 + 300.000 = 1.000.000. Si el 5 % se aplicara a todo el volumen sería 1.300.000: la regla del tramo marginal ahorra 300.000, y por eso la redacción debe ser explícita. La devolución de 1.500.000 se descuenta del tramo más alto: 75.000, y las ventas netas pasan a 24.500.000 con comisión de 925.000. La renovación de 12.000.000 recurrentes al 2 % aporta 240.000. Como las ventas netas son al menos de 24.000.000, se paga el bono de 100.000. La comisión total del mes es 925.000 + 240.000 + 100.000 = 1.265.000. En los bordes: ventas exactamente 10.000.000 pagan 300.000; ventas cero pagan sólo la renovación; una devolución mayor que las ventas del mes no produce comisión negativa sino un saldo a compensar en el periodo siguiente, según la regla escrita.

## ⚠️ Errores habituales

- Aplicar la tasa del tramo alto a todo el volumen sin decirlo.
- Dejar que una devolución produzca una comisión negativa sin regla de compensación.
- Cambiar las reglas a mitad de periodo sin aviso ni versión.
- Entregar la liquidación sin desglose ni forma de impugnar.

## ➕ Extensión

Extensión: agrega una regla de aceleración que pague 1 punto adicional sobre el tramo más alto si se superan 30.000.000 y estima qué comportamiento podría inducir en el último día del mes. Decide si la regla se publica o se descarta.

## 🔗 Clases que lo sostienen

[Clase 06](../clase-06-comisiones-margenes-honorarios-y-success-fees.md).
