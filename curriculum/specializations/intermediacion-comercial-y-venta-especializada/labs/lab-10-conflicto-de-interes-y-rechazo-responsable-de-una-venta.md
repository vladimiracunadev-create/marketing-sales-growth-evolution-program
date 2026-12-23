# Laboratorio 10 — Conflicto de interés y rechazo responsable de una venta

[⬅ Anterior](lab-09-caso-de-intermediacion-tecnologica.md) · [Especialización](../README.md)

## 🎯 Objetivo

Decidir con evidencia no completar una venta de crédito de consumo que excede la capacidad del cliente, documentar el conflicto de interés y el costo de la decisión, y comunicar el rechazo de forma respetuosa.

## 📌 Contexto

El rechazo responsable de una venta es la competencia menos entrenada de la intermediación y la más valiosa. Aquí se practica con una decisión que cuesta dinero al vendedor: se calcula, se registra el conflicto y se redacta un mensaje respetuoso. La enseñanza es que el criterio se fija por escrito antes de la conversación, para que la decisión no dependa de la presión ni de la meta del mes.

## 🧰 Insumos

- El caso de Marcela Díaz, cliente ficticia, y su solicitud de un crédito de 5.000.000 (ver «Datos de práctica»).
- El [registro de conflictos de interés](../../../../templates/intermediation/registro-conflictos-interes.csv) y la [ficha de divulgación](../../../../templates/intermediation/ficha-divulgacion-producto-financiero.md).
- El módulo [venta_financiera.py](../../../../simulations/intermediacion/venta_financiera.py) para el cálculo de cuota y de carga financiera.

## 🪜 Procedimiento

1. Calcula la cuota del crédito solicitado y súmala a las cuotas vigentes de la cliente
2. Calcula la carga financiera sobre el ingreso y compárala con el límite interno de 40 %
3. Determina el monto máximo de cuota adicional que cabe en el límite y qué monto de crédito representa
4. Calcula la comisión que perdería el vendedor al rechazar y regístrala como conflicto de interés
5. Decide si corresponde rechazar, reducir o derivar y justifica con los criterios de la política
6. Redacta el mensaje a la cliente: respetuoso, sin culparla, con la razón y con qué puede hacer
7. Documenta la decisión en el registro y define quién la revisa

## 🗂️ Datos de práctica

Cliente ficticia: Marcela Díaz. Ingreso mensual de 900.000. Cuotas vigentes: 310.000. Solicitud: 5.000.000 a 24 meses con tasa de 2 % mensual (cuota de 264.355). Límite interno: carga financiera total de 40 % del ingreso (360.000). Comisión del vendedor por la venta: 1 % del monto colocado (50.000). Política: ante una carga superior al límite no se ofrece el crédito y se deriva a los canales de orientación que disponga la institución.

## 📥 Entregable

Registro de conflicto de interés completado, decisión documentada con cálculo y mensaje de rechazo a la cliente.

## 📏 Criterios de calidad

- La decisión se apoya en un cálculo reproducible y en una política escrita, no en una intuición.
- El costo del rechazo para el vendedor está registrado y no influye en la decisión.
- El mensaje no promete un producto distinto que tampoco convenga y no presiona.
- El registro tiene un revisor distinto del vendedor.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| La decisión se apoya en un cálculo reproducible y en una política escrita, no en una intuición | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El costo del rechazo para el vendedor está registrado y no influye en la decisión | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El mensaje no promete un producto distinto que tampoco convenga y no presiona | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El registro tiene un revisor distinto del vendedor | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Para 5.000.000 a 24 meses al 2 % mensual, la cuota es de 264.355. Con cuotas vigentes de 310.000 y un ingreso de 900.000, la carga financiera pasa a 574.355, es decir 63,8 % del ingreso, frente al límite de 40 % (360.000). Cabe una cuota adicional de 50.000, equivalente a un crédito de unos 950.000 a 24 meses, que no resuelve la necesidad de la cliente y aumentaría su riesgo. La comisión que pierde el vendedor, de 1 % del monto, es 50.000; se registra como conflicto y no pesa en la decisión. La decisión es no ofrecer el crédito y derivar a los canales de orientación y reprogramación de deudas que la institución disponga, sin prometer resultados. El mensaje dice que, con los compromisos actuales, una nueva cuota superaría lo razonable para sus ingresos y que la prioridad es evitar que se endeude más allá de su capacidad. La decisión la revisa la jefatura de cumplimiento, y la norma de protección al consumidor se aplica como restricción de diseño ([Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438)).

## ⚠️ Errores habituales

- Dejar que la comisión perdida pese en la decisión.
- Ofrecer un monto menor sólo para no perder la venta, aunque siga siendo excesivo.
- Redactar el rechazo culpando a la cliente.
- Decidir sin registro y sin una segunda revisión.

## ➕ Extensión

Extensión: redacta la versión del mensaje para una cliente que reacciona con enojo y se siente discriminada, manteniendo la decisión y ofreciendo la revisión por una segunda persona.

## 🔗 Clases que lo sostienen

[Clase 12](../clase-12-etica-conflicto-de-interes-datos-posventa-y-reclamaciones.md).
