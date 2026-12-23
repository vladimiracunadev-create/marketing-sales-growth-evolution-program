# Laboratorio 04 — CRM de intermediación comercial

[⬅ Anterior](lab-03-analisis-de-rentabilidad-de-una-representacion.md) · [Especialización](../README.md) · [Siguiente ➡](lab-05-seleccion-comparada-de-proveedores.md)

## 🎯 Objetivo

Diseñar y poblar un CRM para un intermediario con dos lados —proveedores y compradores—, con etapas de salida verificable, pronóstico ponderado y comisión esperada, y auditar su calidad de datos.

## 📌 Contexto

Un CRM de intermediación es distinto de uno de ventas directas porque tiene dos lados: la oportunidad pertenece a un comprador pero depende de un proveedor, y la comisión depende de las condiciones del contrato con ese proveedor. El laboratorio obliga a diseñar las etapas con salidas verificables y a medir el pipeline por su valor ponderado y no por su tamaño bruto.

## 🧰 Insumos

- El [modelo de datos del CRM](../../../../templates/intermediation/crm-intermediacion-modelo.csv) con campos de cuenta, oportunidad, proveedor, comisión y consentimiento de datos.
- El módulo [crm.py](../../../../simulations/intermediacion/crm.py), que carga oportunidades, calcula el pronóstico y marca los registros incompletos.
- Las ocho oportunidades sintéticas del trimestre (ver «Datos de práctica») y la [plantilla de propuesta comercial](../../../../templates/intermediation/propuesta-comercial.md).

## 🪜 Procedimiento

1. Define cinco etapas con un criterio de salida observable para cada una, escrito como un hecho que ocurrió y no como una intención
2. Asigna una probabilidad histórica a cada etapa y justifica de dónde sale; si no existe historia, di que es una hipótesis
3. Carga las ocho oportunidades y calcula el monto total, el pronóstico ponderado y la comisión esperada al 8 %
4. Audita la calidad de datos: oportunidades sin siguiente paso fechado, sin proveedor asociado o sin base legal para el contacto
5. Calcula la cobertura del pipeline respecto de la meta de comisión trimestral y decide qué etapa necesita más oportunidades
6. Define tres reportes que el CRM debe producir y para quién
7. Redacta las reglas de privacidad del CRM: qué dato se guarda, con qué base, por cuánto tiempo y quién puede verlo

## 🗂️ Datos de práctica

Ocho oportunidades sintéticas del trimestre (monto, probabilidad según etapa): 1) 4.000.000, 80 %; 2) 2.500.000, 60 %; 3) 6.000.000, 40 %; 4) 1.800.000, 20 % sin siguiente paso fechado; 5) 3.200.000, 60 %; 6) 900.000, 80 %; 7) 5.000.000, 20 % sin siguiente paso fechado; 8) 2.200.000, 40 %. Comisión media de 8 %. Meta de comisión del trimestre: 1.500.000. Campos del modelo: cuenta, contacto, proveedor, etapa, monto, probabilidad, comisión esperada, siguiente paso, fecha del paso, base de tratamiento del dato.

## 📥 Entregable

Modelo de datos validado, tablero con pronóstico ponderado y comisión esperada, informe de calidad de datos y política de privacidad del CRM de una página.

## 📏 Criterios de calidad

- Cada etapa tiene una salida verificable y no depende de la opinión del vendedor.
- El pronóstico se calcula con probabilidades declaradas y separa el pipeline bruto del ponderado.
- La auditoría de datos identifica registros concretos y propone una corrección para cada uno.
- La política de privacidad limita los datos al propósito y define un plazo de conservación.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Cada etapa tiene una salida verificable y no depende de la opinión del vendedor | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El pronóstico se calcula con probabilidades declaradas y separa el pipeline bruto del ponderado | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La auditoría de datos identifica registros concretos y propone una corrección para cada uno | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La política de privacidad limita los datos al propósito y define un plazo de conservación | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

El pipeline bruto suma 25.600.000 y el ponderado 11.980.000 con las probabilidades 80 %, 60 %, 40 % y 20 % por etapa; la comisión esperada al 8 % es 958.400. Si la meta del trimestre es 1.500.000 de comisión, la cobertura ponderada es 64 %, de modo que faltan 541.600 de comisión, que con las mismas conversiones exigen unos 14,5 millones brutos adicionales de pipeline, o subir la tasa de cierre; la etapa que más limita es la de propuesta enviada. La auditoría marca dos oportunidades sin siguiente paso fechado (la 4 y la 7), que no deberían contarse como activas hasta tenerlo. El criterio de salida correcto de «propuesta enviada» es «el cliente recibió la propuesta y se agendó una revisión», no «mandé el correo». La política de privacidad exige base y finalidad para cada dato personal, minimización y plazo de conservación, según [Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272).

## ⚠️ Errores habituales

- Contar oportunidades sin siguiente paso fechado como si estuvieran activas.
- Definir etapas por intención del vendedor y no por un hecho observable.
- Usar probabilidades sin historia y presentarlas como estadística.
- Guardar datos personales sin base ni plazo de conservación.

## ➕ Extensión

Extensión: agrega al modelo el origen de cada oportunidad (referido, evento, prospección propia) y calcula la tasa de cierre por origen para decidir dónde invertir el próximo trimestre.

## 🔗 Clases que lo sostienen

[Clase 08](../clase-08-captacion-seleccion-de-proveedores-propuestas-y-crm.md).
