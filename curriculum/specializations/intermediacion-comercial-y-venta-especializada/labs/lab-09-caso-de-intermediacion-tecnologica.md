# Laboratorio 09 — Caso de intermediación tecnológica

[⬅ Anterior](lab-08-proyecto-de-representacion-comercial-internacional.md) · [Especialización](../README.md) · [Siguiente ➡](lab-10-conflicto-de-interes-y-rechazo-responsable-de-una-venta.md)

## 🎯 Objetivo

Evaluar si Ruta Andina puede recomendar a un cliente un software de facturación de un tercero cobrando una comisión por referido, comparando el costo total a tres años y diseñando la divulgación y el control del conflicto.

## 📌 Contexto

La intermediación de servicios tecnológicos es fácil de justificar —el cliente no sabe elegir— y fácil de pervertir, porque la comisión suele ser más alta justo donde el servicio es menos adecuado. El laboratorio obliga a calcular el costo de propiedad a tres años, a ajustar por los requisitos que no se cumplen y a escribir la declaración de la comisión antes de proponer.

## 🧰 Insumos

- Las tres ofertas de software ficticias, con costo mensual, implementación, integración y comisión por referido (ver «Datos de práctica»).
- La [plantilla de propuesta comercial](../../../../templates/intermediation/propuesta-comercial.md) y el [registro de conflictos de interés](../../../../templates/intermediation/registro-conflictos-interes.csv).
- El módulo [proveedores.py](../../../../simulations/intermediacion/proveedores.py) para calcular el costo total de propiedad y la sensibilidad.

## 🪜 Procedimiento

1. Escribe los requisitos del cliente: integración con la agenda, volumen de documentos, soporte en español y portabilidad de datos
2. Calcula el costo total a tres años de cada oferta, sumando licencias, implementación e integración
3. Marca qué ofertas incumplen un requisito y añade el costo de cumplirlo
4. Calcula la comisión por referido de cada oferta y compárala con la diferencia de costo para el cliente
5. Decide la recomendación con el criterio del cliente y escribe la declaración de la comisión
6. Redacta las cláusulas de transparencia de la propuesta: relación con el proveedor, comisión, alternativas consideradas y responsabilidad por la implementación
7. Define qué datos del cliente se comparten con el proveedor y con qué base

## 🗂️ Datos de práctica

Cliente ficticio: Taller Los Aromos necesita facturación integrada con su agenda de citas. Ofertas: FacturaNube, 38.000 mensuales, implementación de 300.000, integra la agenda, comisión por referido de 15 % del primer año. Contafácil, 29.000 mensuales, implementación de 650.000 e integración de 400.000, comisión de 10 %. Boletix, 45.000 mensuales, sin implementación, no integra la agenda (integración a medida de 600.000), comisión de 20 %. Horizonte: 36 meses.

## 📥 Entregable

Propuesta de una página con comparación a tres años, recomendación, declaración de comisión y cláusulas de transparencia.

## 📏 Criterios de calidad

- La comparación incluye costos de implementación e integración, no sólo la mensualidad.
- La recomendación no depende de la comisión y la declara por escrito al cliente.
- La propuesta distingue qué hace Ruta Andina —recomendar— y qué hace el proveedor —prestar el servicio—.
- El intercambio de datos se limita a lo necesario y tiene base de tratamiento.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| La comparación incluye costos de implementación e integración, no sólo la mensualidad | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La recomendación no depende de la comisión y la declara por escrito al cliente | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La propuesta distingue qué hace Ruta Andina —recomendar— y qué hace el proveedor —prestar el servicio— | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El intercambio de datos se limita a lo necesario y tiene base de tratamiento | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

El costo a tres años es 1.668.000 para FacturaNube (38.000 por 36 meses más 300.000 de implementación), 2.094.000 para Contafácil (29.000 por 36, más 650.000 y 400.000) y 1.620.000 para Boletix (45.000 por 36). Boletix parece la más barata, pero no integra la agenda y la integración a medida cuesta 600.000, de modo que su costo efectivo es 2.220.000. La recomendación para el cliente es FacturaNube. Las comisiones por referido sobre el primer año serían 68.400 (15 % de 456.000), 34.800 (10 % de 348.000) y 108.000 (20 % de 540.000): la más alta corresponde a la opción que no conviene, y ese es el conflicto que se declara. La propuesta dice que Ruta Andina recibe una comisión de 68.400 del proveedor recomendado, que consideró otras dos alternativas y que no responde por el servicio del proveedor. Los datos compartidos se limitan a lo necesario para activar el servicio y se rigen por [Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272).

## ⚠️ Errores habituales

- Comparar sólo la mensualidad y olvidar implementación e integración.
- Dejar de lado un requisito del cliente porque la oferta paga mejor.
- Declarar la comisión en letra pequeña o después de la decisión.
- Compartir con el proveedor más datos del cliente de los necesarios.

## ➕ Extensión

Extensión: añade un cuarto proveedor que no paga comisión y compara si la recomendación cambia. Describe cómo declararías esa ausencia de comisión sin convertirla en un argumento de venta.

## 🔗 Clases que lo sostienen

[Clase 05](../clase-05-marketplaces-referidos-afiliacion-y-servicios-tecnologicos.md).
