# Laboratorio 06 — Plan de ventas de productos bancarios

[⬅ Anterior](lab-05-seleccion-comparada-de-proveedores.md) · [Especialización](../README.md) · [Siguiente ➡](lab-07-simulador-de-venta-consultiva-financiera.md)

## 🎯 Objetivo

Elaborar el plan trimestral de ventas de una cuenta empresarial de un banco ficticio, con embudo, ficha de divulgación, incentivos que no empujan a vender mal y controles de cumplimiento.

## 📌 Contexto

Las ventas bancarias fallan cuando el cliente descubre un costo que no le dijeron. Por eso el plan parte de la ficha de divulgación y recién después del embudo. El ejercicio muestra que una buena ficha, un incentivo con reversión y una muestra auditada hacen más por el resultado de largo plazo que una campaña. El producto y el banco son ficticios y el plan no reemplaza ni resume la regulación financiera.

## 🧰 Insumos

- La [ficha de divulgación de producto financiero](../../../../templates/intermediation/ficha-divulgacion-producto-financiero.md) y el [plan de ventas bancarias](../../../../templates/intermediation/plan-ventas-bancarias.md).
- El módulo [venta_financiera.py](../../../../simulations/intermediacion/venta_financiera.py) con la calculadora de costo total ilustrativo y el embudo.
- Las condiciones sintéticas de la «Cuenta Pyme Altiplano» de un banco ficticio (ver «Datos de práctica»). La teoría financiera se consulta en el programa hermano finance-and-banking-evolution-program.

## 🪜 Procedimiento

1. Completa la ficha con costo mensual, comisiones por uso, requisitos, restricciones, riesgos y forma de cierre del producto, en lenguaje que entienda un dueño de taller
2. Calcula el costo anual de la cuenta para dos perfiles de uso del cliente
3. Construye el embudo trimestral: contactos, reuniones, propuestas y aperturas, con las tasas de conversión supuestas
4. Define la meta de aperturas y el número de contactos que exige
5. Diseña el incentivo del ejecutivo con un mecanismo de reversión si la cuenta se cierra dentro de 90 días y sin pago por uso de productos de crédito asociados
6. Escribe los controles de cumplimiento: quién revisa la ficha, qué guion está prohibido y cómo se audita una muestra de ventas
7. Redacta el plan de una página con riesgos y responsables

## 🗂️ Datos de práctica

Producto ficticio: «Cuenta Pyme Altiplano» de un banco ficticio. Costo mensual 6.900; 20 transferencias gratuitas al mes y 350 por cada una adicional; sin comisión de apertura; cierre sin costo. Perfiles: cliente con 12 transferencias al mes y cliente con 35. Línea de crédito asociada (ilustrativa): interés de 1,8 % mensual sobre el saldo, sin capitalización. Meta: 30 aperturas en el trimestre. Conversión supuesta: contacto a reunión 30 %, reunión a propuesta 50 %, propuesta a apertura 50 %. Incentivo propuesto: 12.000 por apertura, reversible si se cierra dentro de 90 días.

## 📥 Entregable

Plan trimestral de ventas bancarias con ficha de divulgación completa, embudo, incentivo con reversión y controles de cumplimiento.

## 📏 Criterios de calidad

- La ficha declara el costo total en pesos para un caso de uso concreto, no sólo una tasa o un porcentaje.
- El embudo parte de la meta y calcula hacia atrás los contactos necesarios.
- El incentivo no paga por vender productos adicionales que el cliente no pidió.
- Los controles incluyen una muestra de ventas auditada y un canal de reclamos.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| La ficha declara el costo total en pesos para un caso de uso concreto, no sólo una tasa o un porcentaje | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El embudo parte de la meta y calcula hacia atrás los contactos necesarios | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El incentivo no paga por vender productos adicionales que el cliente no pidió | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| Los controles incluyen una muestra de ventas auditada y un canal de reclamos | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Para un cliente con 12 transferencias mensuales, el costo mensual es 6.900 y el anual 82.800 sin comisiones por uso; para uno con 35 transferencias, con 20 gratuitas y 350 por cada una adicional, el costo mensual es 6.900 + 15 × 350 = 12.150 y el anual 145.800: la ficha debe mostrar ambos casos. El embudo hacia atrás para 30 aperturas con aceptación de 50 % exige 60 propuestas, con 50 % de reunión a propuesta exige 120 reuniones, y con 30 % de contacto a reunión exige 400 contactos. El incentivo de 12.000 por apertura cuesta 360.000 con 30 aperturas, y se revierte si la cuenta se cierra antes de 90 días. El plan no condiciona el pago a la contratación de créditos ni de seguros, y exige una muestra mensual de 10 % de las ventas revisada por cumplimiento. Los productos que requieren autorización regulatoria, como los de [Ley 21.521](https://www.bcn.cl/leychile/navegar?idNorma=1187323), se derivan.

## ⚠️ Errores habituales

- Mostrar sólo el costo mensual y no el costo para un caso de uso real.
- Pagar incentivos por productos adicionales que el cliente no pidió.
- Usar un guion con urgencia artificial.
- No auditar una muestra de ventas ni medir cierres tempranos.

## ➕ Extensión

Extensión: simula una muestra de 10 ventas, en la que dos tienen un guion con urgencia artificial, y redacta el informe de cumplimiento con la acción correctiva para el ejecutivo y para el diseño del incentivo.

## 🔗 Clases que lo sostienen

[Clase 10](../clase-10-productos-financieros-y-bancarios-comunicacion-clara.md).
