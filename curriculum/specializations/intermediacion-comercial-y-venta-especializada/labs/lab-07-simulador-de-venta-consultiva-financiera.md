# Laboratorio 07 — Simulador de venta consultiva financiera

[⬅ Anterior](lab-06-plan-de-ventas-de-productos-bancarios.md) · [Especialización](../README.md) · [Siguiente ➡](lab-08-proyecto-de-representacion-comercial-internacional.md)

## 🎯 Objetivo

Practicar una conversación de venta consultiva de un crédito de capital de trabajo: descubrir la necesidad, calcular cuota y costo total, comunicar riesgos y condiciones, y reconocer cuándo la solicitud excede la capacidad de pago o el límite de la asesoría.

## 📌 Contexto

La venta consultiva financiera tiene dos riesgos opuestos: vender sin entender la necesidad, y asesorar sin autorización. El simulador obliga a calcular la capacidad de pago antes de ofrecer y a escribir en qué momento una pregunta del cliente cruza la frontera de la asesoría. Quien practica este ejercicio descubre que reducir el monto de una venta suele ser la mejor manera de que esa venta no se convierta en un reclamo.

## 🧰 Insumos

- El guion de la conversación con Taller Los Aromos, cliente ficticio que pide 8.000.000 (ver «Datos de práctica»).
- El módulo [venta_financiera.py](../../../../simulations/intermediacion/venta_financiera.py) con la función de cuota francesa, costo total y relación cuota/flujo libre.
- La [ficha de divulgación de producto financiero](../../../../templates/intermediation/ficha-divulgacion-producto-financiero.md) y el [registro de conflictos de interés](../../../../templates/intermediation/registro-conflictos-interes.csv).

## 🪜 Procedimiento

1. Prepara cinco preguntas de descubrimiento sobre el uso del dinero, la fuente de pago, los compromisos vigentes y el plazo de necesidad
2. Calcula la cuota y el costo total del crédito pedido a 12 meses con la tasa del guion
3. Calcula la relación entre la cuota y el flujo libre mensual del cliente y compárala con el límite interno de 60 %
4. Calcula el monto máximo que cabe en el límite a 24 meses y la cuota correspondiente
5. Redacta cómo explicarías en voz alta costo total, mora, prepago y qué ocurre si el cliente no puede pagar
6. Distingue qué parte de la conversación es venta y cuál sería asesoría financiera autorizada que te corresponde derivar
7. Registra tu conflicto de interés, si existe, y decide qué le dices al cliente sobre tu incentivo

## 🗂️ Datos de práctica

Cliente ficticio: Taller Los Aromos. Solicita 8.000.000 de capital de trabajo. Tasa de la oferta: 1,5 % mensual, cuotas iguales (sistema francés). Flujo libre mensual declarado por el cliente: 450.000. Límite interno: la cuota no puede superar 60 % del flujo libre (270.000). Cuotas calculadas: 733.440 a 12 meses y 399.393 a 24 meses. Monto máximo que cabe en el límite a 24 meses: unos 5.400.000. El cliente menciona que quiere el dinero para cubrir pérdidas de los últimos meses.

## 📥 Entregable

Guion de la conversación con cálculos, ficha completada y registro de lo que se deriva a asesoría autorizada y de lo que se declara sobre el incentivo.

## 📏 Criterios de calidad

- La conversación comunica el costo total en pesos y no se limita a la cuota mensual.
- El cálculo de capacidad usa el flujo libre declarado por el cliente y se explicita como supuesto.
- La oferta final no excede el límite de capacidad aunque el cliente pida más.
- La conversación declara el incentivo cuando influye y no hace promesas sobre el futuro del negocio del cliente.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| La conversación comunica el costo total en pesos y no se limita a la cuota mensual | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El cálculo de capacidad usa el flujo libre declarado por el cliente y se explicita como supuesto | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La oferta final no excede el límite de capacidad aunque el cliente pida más | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La conversación declara el incentivo cuando influye y no hace promesas sobre el futuro del negocio del cliente | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Al 1,5 % mensual, 8.000.000 a 12 meses tiene una cuota de 733.440, un total pagado de 8.801.279 y un costo financiero de 801.279. Con un flujo libre de 450.000 al mes, la cuota supera el flujo en 63 %, de modo que la solicitud no es viable. A 24 meses, la cuota baja a 399.393, pero equivale a 88,7 % del flujo libre, más allá del límite de 60 % (270.000); el monto que cabe en ese límite a 24 meses es de unos 5.400.000, con cuota cercana a 270.000. La ejecutiva ofrece el monto menor, explica el costo total y deja constancia de que el cliente puede aceptar o rechazar. No predice que el negocio crecerá ni recomienda endeudarse para cubrir pérdidas operativas: eso es asesoría y se deriva. Si su incentivo depende del monto colocado, lo declara y pide al supervisor que revise la venta.

## ⚠️ Errores habituales

- Hablar de la cuota y no del costo total.
- Tomar el flujo libre sin preguntarlo o sin declararlo como supuesto.
- Recomendar endeudarse para cubrir pérdidas operativas.
- No declarar el incentivo cuando depende del monto colocado.

## ➕ Extensión

Extensión: repite la conversación con un cliente cuyo flujo libre sea de 1.200.000 y compara qué cambia en la oferta, en la explicación del riesgo y en lo que se deriva.

## 🔗 Clases que lo sostienen

[Clase 11](../clase-11-venta-consultiva-financiera-y-limites-con-la-asesoria.md).
