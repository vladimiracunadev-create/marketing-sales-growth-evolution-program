# Clase 07 — Ingresos recurrentes, reversión de comisiones, gastos y rentabilidad por cliente y canal

Clase 7 de 12 de la especialización [Intermediación comercial, representación, distribución y venta especializada](README.md). Nivel de dominio: **3 · Operación**. Dura unos 180 minutos más el laboratorio asociado. Se cursa como ruta transversal y puede leerse antes de la ampliación de la clase anfitriona 22.08.

[⬅ Anterior](clase-06-comisiones-margenes-honorarios-y-success-fees.md) · [Especialización](README.md) · [Siguiente ➡](clase-08-captacion-seleccion-de-proveedores-propuestas-y-crm.md)

## 🎯 Propósito

Una comisión anunciada no es un ingreso: es una expectativa que se confirma cuando el cliente paga, permanece y no devuelve. El intermediario que sólo mira la venta cerrada ve un ingreso bruto; el que mira la cartera recurrente, descuenta las reversiones, imputa los gastos comerciales y calcula el margen de contribución por cliente y por canal ve un negocio. Esta clase enseña a construir ese estado de resultados, a diseñar incentivos que no premien lo que luego se revierte y a reconocer los tres patrones que lo falsean: gaming, sandbagging y churn oculto.

**Pregunta que responde la clase.** ¿Cuánto de lo que parece ganado se queda realmente en el bolsillo del intermediario después de bajas, devoluciones, reversiones y gastos, y qué canal merece más esfuerzo?

## 🧭 Agenda sugerida (180 minutos)

- **0–25 min.** Lee las definiciones y los conceptos; comprueba que puedes explicar cada uno con un ejemplo propio.
- **25–75 min.** Estudia los fundamentos y las distinciones: anota qué afirmación cambiaría una decisión en tu práctica.
- **75–110 min.** Sigue el método paso a paso sobre los ejemplos resueltos, sin mirar la resolución, y compara.
- **110–150 min.** Resuelve los casos progresivos y justifica cada decisión con la matriz.
- **150–180 min.** Responde las preguntas de comprobación sin volver al texto y empieza el laboratorio 03.

### Resultados de aprendizaje

- calcular el ingreso neto de una cartera recurrente aplicando comisión de alta, comisión recurrente, notas de crédito y reversión escalonada.
- diseñar una cláusula de reversión con periodo de gracia y justificar cada tramo con la causa económica que cubre.
- construir un estado de resultados por cliente y por canal con margen de contribución, payback y relación LTV/CAC del intermediario.
- distinguir bonificación por objetivos de comisión y detectar cuándo un umbral induce gaming o sandbagging.
- identificar churn oculto y cartera inflada mediante indicadores de retención, cobranza efectiva y antigüedad de la cartera.

## 🧠 Modelo mental

[![Modelo mental de la clase 07: Ingresos recurrentes, reversión de comisiones, gastos y rentabilidad por cliente y canal](modelos/modelo-07.svg)](modelos/modelo-07.svg)

El diagrama se construye con el método y los conceptos de esta clase. Las insignias **↔ n** indican en qué pasos se usa el vocabulario de cada concepto. Descripción textual del método:

1. Mapear el ciclo completo de cada comisión: devengo, facturación, cobro y consolidación, con las fechas y los responsables
2. Listar las causas de baja, impago, devolución y anulación y asignar a cada una quién carga el efecto y con qué evidencia
3. Definir la ventana de reversión por tramos con su justificación económica y su porcentaje
4. Calcular la comisión neta de cada cliente mes a mes aplicando alta, recurrente, notas de crédito y reversiones
5. Imputar los gastos comerciales atribuibles por cliente y repartir los compartidos con un criterio escrito
6. Obtener margen de contribución, payback y relación LTV/CAC por cliente y por canal, con la retención observada
7. Revisar los incentivos buscando conductas que mejoren la métrica y empeoren el negocio, y corregir el diseño
8. Documentar supuestos, fuentes de datos y fecha de corte para que el cálculo sea reproducible por un tercero

## 🔤 Definiciones

**Definición simple.** Un ingreso recurrente es una comisión que se repite mientras el cliente siga pagando; una reversión es la devolución de una comisión que ya se cobró cuando el negocio que la justificó se cae.

**Definición formal.** Ingreso recurrente del intermediario es la comisión periódica devengada sobre un flujo de facturación repetido de un cliente intermediado, condicionada a la vigencia del contrato subyacente y al pago efectivo del cliente. La reversión (clawback) es la obligación contractual de restituir total o parcialmente una comisión pagada cuando, dentro de una ventana definida, ocurre una baja, un impago, una devolución o una anulación del negocio que la originó. La rentabilidad por cliente o canal es el margen de contribución, es decir, el ingreso neto menos los gastos comerciales directamente atribuibles, medido contra el costo de adquirirlo y el valor que genera durante su permanencia.

## 🧩 Conceptos centrales

| Concepto | Definición operacional |
|---|---|
| ingreso recurrente | comisión que se repite en cada periodo de facturación mientras el contrato del cliente siga vigente y pagado |
| comisión de alta | pago único, generalmente anticipado, por conseguir y activar al cliente; es la más expuesta a reversión |
| comisión de renovación | pago por la continuidad del cliente al vencer un periodo contratado; premia retención, no sólo captura |
| reversión o clawback | devolución o compensación de una comisión ya pagada cuando el negocio se cae dentro de la ventana pactada |
| periodo de gracia | ventana inicial en la que la baja no revierte la comisión, o en la que la reversión es parcial; reparte el riesgo entre las partes |
| margen de contribución | ingreso neto menos los gastos comerciales atribuibles al cliente o canal, antes de costos generales |
| payback del intermediario | meses necesarios para que las comisiones netas de un cliente cubran lo gastado en conseguirlo |
| LTV/CAC del intermediario | relación entre el ingreso neto esperado durante la vida del cliente y el costo de adquirirlo |
| churn oculto | pérdida de clientes que no aparece en el indicador reportado porque se mide de forma que la esconde |

## 📖 Fundamentos

La primera disciplina del intermediario recurrente es distinguir devengar, facturar, cobrar y consolidar. La comisión se devenga cuando el cliente consume o paga el servicio, se factura al proveedor según el calendario del contrato, se cobra cuando el proveedor liquida y se consolida cuando vence la ventana de reversión. Un estado de resultados honesto reconoce el ingreso en el punto que el contrato lo hace firme, no en el que el vendedor lo celebra. Esto parece contable, pero cambia conductas: si el equipo cobra su comisión de alta el día de la firma y la empresa la consolida a los 180 días, los dos miden cosas distintas y el desacuerdo se descubre recién cuando el proveedor descuenta una baja.

El ingreso recurrente cambia la economía de la representación porque convierte una venta en una cartera. La comisión de alta paga el esfuerzo de captura; la comisión recurrente paga la permanencia y, por tanto, la calidad del cliente que se trajo. Un diseño sólo con comisión de alta atrae a quien cierra rápido sin mirar si el cliente se queda; un diseño sólo recurrente deja al intermediario sin caja durante el periodo de captura y encarece su financiamiento. La mayoría de los contratos sanos combinan ambos con una proporción coherente con el costo de captar y con el horizonte durante el cual el intermediario puede influir razonablemente en la permanencia del cliente.

La comisión por renovación es una herramienta distinta de la recurrente. La recurrente se paga mes a mes mientras exista el flujo; la de renovación se paga al cruzar un umbral de decisión del cliente, como el vencimiento anual. Se justifica cuando el intermediario realiza trabajo real en ese momento: revisar el uso, renegociar condiciones, reemplazar un contacto que se fue. Si el intermediario no hace nada, pagar renovación es pagar una renta sin servicio, y el proveedor tiene razón en revisarla. Si hace el trabajo y el proveedor la elimina, el intermediario queda con la obligación de servir sin retribución. Por eso conviene escribir qué actividades se esperan en la renovación y cómo se verifican.

La reversión es el mecanismo con que se reparte el riesgo de que el cliente captado no sea bueno. Sin reversión, el proveedor asume todo el riesgo de baja temprana y tenderá a pagar menos o a exigir más condiciones. Con reversión total e ilimitada, el intermediario asume un riesgo que no controla, como una quiebra del cliente o un cambio de producto del proveedor, y exigirá una comisión mayor o dejará de representar. La reversión escalonada por periodo cubre una idea intermedia: en los primeros meses la baja suele reflejar mala calificación y se revierte casi todo; después refleja decisiones del cliente o del proveedor y se revierte menos o nada. Cada tramo debe poder explicarse por su causa económica.

Las causas de reversión deben listarse y separarse. Un impago del cliente, una cancelación voluntaria, una devolución por garantía, una anulación por error de facturación y una terminación por incumplimiento del proveedor son hechos distintos. No es razonable que el intermediario devuelva comisión cuando el proveedor incumplió o descontinuó el producto; tampoco que la conserve cuando entregó datos falsos del cliente. Un contrato claro define quién carga cada causa, qué evidencia la acredita y cuánto plazo tiene el proveedor para reclamarla, de modo que la liquidación no se convierta en una negociación mensual. La norma comercial aplicable al mandato y a la comisión mercantil, [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974), entrega el marco; el contrato precisa los detalles.

Los gastos comerciales completan el cuadro y casi siempre se subestiman. Viajes, ferias, muestras, demostraciones, licencias de herramientas, atención de preventa, tiempo de especialistas y costo financiero de esperar los pagos son gastos que la comisión debe cubrir. Un gasto es atribuible cuando desaparecería si el cliente o el canal desaparecieran; un gasto compartido se reparte con un criterio explícito y estable, no con el que más favorece al canal que se quiere defender. El margen de contribución sirve para decidir dónde seguir invirtiendo; el resultado después de costos generales sirve para saber si el negocio completo es viable. Confundirlos produce canales que parecen rentables sólo porque se les cargó poco.

La rentabilidad por cliente y canal se mide con tres números que se leen juntos. El margen de contribución dice si cada cliente deja algo después de sus gastos; el payback dice cuánto tarda en recuperarse la inversión de captura; la relación entre el valor de vida y el costo de adquisición dice cuántas veces se recupera esa inversión durante la permanencia esperada. Un canal con payback de doce meses y retención baja puede ser peor que uno con payback de tres. El valor de vida depende de la retención: si cada año se pierde el treinta por ciento de los clientes, la vida esperada es de poco más de tres años, y proyectar diez es optimismo, no cálculo.

Los incentivos mal diseñados son la fuente más frecuente de ingresos que luego se revierten. El gaming ocurre cuando el vendedor optimiza la métrica y no el objetivo: cierra clientes que sabe que no pagarán, divide un contrato para cruzar un umbral o adelanta la firma al cierre del trimestre. El sandbagging consiste en retrasar cierres para caer en un periodo con tasa o umbral más favorable. El churn oculto aparece cuando se mide retención de logos y no de ingresos, o se excluyen los clientes dados de baja durante la gracia. La respuesta no es desconfiar del equipo, sino diseñar el incentivo para que lo conveniente para el vendedor sea también lo conveniente para el proveedor y para el cliente.

El caso de Wells Fargo de 2016 es el ejemplo más citado de lo que ocurre cuando metas de venta agresivas se combinan con una medición que no verifica el valor para el cliente: se abrieron cuentas que los clientes no habían autorizado para cumplir objetivos. Aunque el sector, la escala y la regulación son distintos, la lección se traslada a cualquier intermediario: lo que se mide y se paga es lo que se produce. Una comisión que premia el volumen sin verificar permanencia, pago y consentimiento del cliente incentiva la conducta que después se sanciona, se revierte y daña la reputación del intermediario y de quien lo contrató. La corrección empieza por la medición: antes de discutir la ética del equipo, se revisa qué premia exactamente la fórmula y qué no verifica.

### Distinciones que evitan errores

- **Comisión no es remuneración laboral.** la comisión mercantil retribuye un resultado de un intermediario independiente; el sueldo variable de un trabajador depende de un vínculo de subordinación que se analiza con [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436)
- **Devengar no es cobrar.** devengar reconoce el derecho; cobrar es recibir el dinero; consolidar es que ya no pueda revertirse
- **Reversión no es multa.** la reversión devuelve un ingreso que dejó de estar justificado; la multa sanciona un incumplimiento y requiere cláusula penal específica
- **Bonificación no es comisión.** la bonificación premia un objetivo agregado en un periodo; la comisión se vincula a cada negocio
- **Margen de contribución no es utilidad.** el margen resta los gastos atribuibles; la utilidad resta además los costos generales y financieros
- **Retención de logos no es retención de ingresos.** perder pocos clientes pequeños no equivale a perder pocos ingresos; hay que medir ambas
- **Ingreso recurrente no es ingreso garantizado.** depende de que el contrato siga vigente, de que el cliente pague y de que el proveedor liquide

## 🛠️ Método paso a paso

1. mapear el ciclo completo de cada comisión: devengo, facturación, cobro y consolidación, con las fechas y los responsables.
2. listar las causas de baja, impago, devolución y anulación y asignar a cada una quién carga el efecto y con qué evidencia.
3. definir la ventana de reversión por tramos con su justificación económica y su porcentaje.
4. calcular la comisión neta de cada cliente mes a mes aplicando alta, recurrente, notas de crédito y reversiones.
5. imputar los gastos comerciales atribuibles por cliente y repartir los compartidos con un criterio escrito.
6. obtener margen de contribución, payback y relación LTV/CAC por cliente y por canal, con la retención observada.
7. revisar los incentivos buscando conductas que mejoren la métrica y empeoren el negocio, y corregir el diseño.
8. documentar supuestos, fuentes de datos y fecha de corte para que el cálculo sea reproducible por un tercero.

## ⚖️ Matriz de decisión

Estas decisiones recurren en cualquier representación con ingresos repetidos. La columna de condición indica la evidencia mínima antes de actuar.

| Situación | Decisión | Condición que la sostiene | Si falla |
|---|---|---|---|
| El cliente cancela dentro de la primera ventana | revertir según el tramo y registrar la causa | la baja está acreditada y el cliente fue calificado por el intermediario | se discute la causa y la liquidación se retrasa |
| El cliente cancela por incumplimiento del proveedor | no revertir; reclamar al proveedor la recurrencia perdida si el contrato lo prevé | existe constancia del incumplimiento | el intermediario financia un riesgo ajeno |
| Nota de crédito por error de facturación del proveedor | ajustar sólo el mes afectado, sin tocar la comisión de alta | la nota enlaza con la factura original | se revierte más de lo debido y se erosiona la confianza |
| Un canal tiene payback largo y retención baja | reducir inversión o rediseñar el canal antes de escalar | el payback y la retención están medidos con datos propios | se escala un canal que pierde dinero con cada cliente nuevo |
| Un vendedor concentra cierres en el último día del periodo | revisar calidad de cartera y comportamiento antes de pagar bonos | se compara retención de esos cierres con el resto | se institucionaliza el sandbagging y el adelanto de firmas |
| El proveedor propone eliminar la comisión de renovación | negociar a cambio de actividad verificable o ajustar la comisión de alta | se documenta qué trabajo se hace en la renovación | el intermediario pierde incentivo para retener sin que lo advierta |
| La retención de logos es alta pero la de ingresos cae | investigar bajas de clientes grandes y concentración de cartera | se mide retención neta de ingresos mensual | se reporta salud que no existe y se descubre al perder el cliente ancla |

## 🧮 Ejemplo resuelto

**Enunciado.** Ruta Andina SpA (datos sintéticos, cifras en miles de pesos) intermedia para un proveedor de software de gestión una cartera de ocho clientes activados el mismo mes, con facturación mensual de A 1.200, B 900, C 1.500, D 600, E 2.000, F 750, G 1.050 y H 1.000. El contrato paga una comisión de alta del 50 % del primer mes y una comisión recurrente del 8 % del valor efectivamente cobrado desde el mes 2. Revierte el 100 % de la comisión de alta si el cliente cancela dentro de los primeros 90 días, el 50 % entre los días 91 y 180 y nada después. El cliente D cancela tras facturar 2 meses; F cancela tras facturar 5 meses; a G se le emite una nota de crédito por el mes 4 completo. Calcula la comisión neta de los primeros seis meses.

**Resolución.**

1. La facturación mensual conjunta es 1.200 + 900 + 1.500 + 600 + 2.000 + 750 + 1.050 + 1.000 = 9.000. La comisión de alta es 50 % de 9.000 = 4.500.
2. Mes 2: se cobran los ocho clientes, 9.000; comisión recurrente 8 % = 720.
3. Mes 3: D ya canceló; se cobran 9.000 − 600 = 8.400; comisión 8 % = 672.
4. Mes 4: además se devuelve el mes de G (nota de crédito de 1.050); se cobran 8.400 − 1.050 = 7.350; comisión 8 % = 588.
5. Mes 5: G vuelve a pagar y F paga su último mes; se cobran 8.400; comisión 8 % = 672.
6. Mes 6: F ya canceló; se cobran 8.400 − 750 = 7.650; comisión 8 % = 612. La recurrente acumulada es 720 + 672 + 588 + 672 + 612 = 3.264 y el bruto de los seis meses es 4.500 + 3.264 = 7.764.
7. Reversión de D: canceló a los 60 días, dentro del primer tramo; se devuelve 100 % de su alta, que era 50 % de 600 = 300.
8. Reversión de F: canceló a los 150 días, en el segundo tramo; se devuelve 50 % de su alta, que era 50 % de 750 = 375, es decir 187,5. La reversión total es 300 + 187,5 = 487,5.
9. La comisión neta es 7.764 − 487,5 = 7.276,5. Una proyección ingenua, que supusiera los ocho clientes pagando los seis meses, habría dado 4.500 + 8 % × 9.000 × 5 = 8.100.

**Resultado.** La comisión neta real es 7.276,5 miles, 823,5 menos que la proyección ingenua de 8.100, una sobreestimación de 10,2 %. De esa diferencia, 487,5 provienen de la reversión de las altas y 336 de los meses no cobrados por bajas y nota de crédito. Lo que se conserva sin riesgo de reversión es mayor sólo cuando vence la ventana de 180 días; antes de eso, una parte de la caja pertenece de forma condicionada al proveedor, y la empresa debe provisionarla.

## 🧮 Segundo ejemplo resuelto

**Enunciado.** Ruta Andina compara dos canales durante un año (datos sintéticos, miles de pesos). El canal de ferias generó 13 clientes, ingresos netos por comisión de 6.000 y gastos comerciales directos de 3.900; su retención anual observada es 70 %. El canal de referidos generó 10 clientes, ingresos netos de 4.000 y gastos de 800; su retención anual es 85 %. El contrato limita la comisión recurrente a cinco años. Calcula margen de contribución, costo de adquisición, payback y relación LTV/CAC, usando la vida esperada 1/(1 − retención) con tope de cinco años.

**Resolución.**

1. Ferias: margen de contribución = 6.000 − 3.900 = 2.100, que es 35 % del ingreso. Referidos: 4.000 − 800 = 3.200, es decir 80 %.
2. Costo de adquisición por cliente: ferias 3.900 / 13 = 300; referidos 800 / 10 = 80.
3. Ingreso anual por cliente: ferias 6.000 / 13 ≈ 461,5; referidos 4.000 / 10 = 400. Ingreso mensual: 38,5 y 33,3.
4. Payback = costo de adquisición / ingreso mensual por cliente: ferias 300 / 38,5 ≈ 7,8 meses; referidos 80 / 33,3 = 2,4 meses.
5. Vida esperada: ferias 1 / (1 − 0,70) = 3,33 años; referidos 1 / (1 − 0,85) = 6,67 años, que el tope contractual limita a 5.
6. Valor de vida por cliente: ferias 461,5 × 3,33 ≈ 1.538; referidos 400 × 5 = 2.000.
7. Relación LTV/CAC: ferias 1.538 / 300 ≈ 5,1; referidos 2.000 / 80 = 25.

**Resultado.** Ambos canales son rentables en margen de contribución, pero el de referidos recupera su inversión en 2,4 meses frente a 7,8 y entrega 25 veces su costo frente a 5,1. La conclusión no es cerrar ferias, que sirven para captar clientes que no llegan por referido, sino fijar un tope de gasto por cliente, medir retención por cohorte y mejorar el servicio posventa hasta acercar la retención del canal al 80 %. Con ese cambio la vida esperada pasaría a 5 años y la relación a unas 7,7 veces, sin gastar más en captar.

## 💻 Código reproducible

**Comisión neta con reversión escalonada y P&L por canal.** El primer bloque reproduce el ejemplo resuelto: separa lo cobrado de lo facturado, aplica los tramos de reversión sobre la comisión de alta y entrega 7.276,5. El segundo calcula contribución, costo de adquisición, payback y LTV/CAC por canal. Cambiar los parámetros, por ejemplo la retención de ferias, permite ver cómo se mueve la rentabilidad. El código no usa dependencias y su resultado debe coincidir con los cálculos a mano; si no coincide, el error está en alguno de los dos.

```python
ALTA, REC = 0.50, 0.08
mrr = {"A": 1200, "B": 900, "C": 1500, "D": 600, "E": 2000, "F": 750, "G": 1050, "H": 1000}
ultimo_mes = {"D": 2, "F": 5}      # último mes facturado antes de la baja
nota_credito = {("G", 4)}          # meses devueltos al cliente

def cobrado(cl, mes):
    if mes > ultimo_mes.get(cl, 99) or (cl, mes) in nota_credito:
        return 0
    return mrr[cl]

def tramo(dias):
    return 1.0 if dias <= 90 else 0.5 if dias <= 180 else 0.0

alta = sum(v * ALTA for v in mrr.values())
recurrente = sum(REC * cobrado(c, m) for c in mrr for m in range(2, 7))
reversion = sum(mrr[c] * ALTA * tramo(30 * ultimo_mes[c]) for c in ultimo_mes)
print("alta", alta, "recurrente", round(recurrente, 1), "reversion", reversion)
print("neto", round(alta + recurrente - reversion, 1))

def canal(ingreso, gasto, clientes, retencion, tope=5):
    cac = gasto / clientes
    anual = ingreso / clientes
    vida = min(1 / (1 - retencion), tope)
    return dict(contribucion=ingreso - gasto, cac=round(cac, 1),
                payback_meses=round(cac / (anual / 12), 1),
                ltv_cac=round(anual * vida / cac, 1))

print("ferias", canal(6000, 3900, 13, 0.70))
print("referidos", canal(4000, 800, 10, 0.85))
```

## 📈 Casos progresivos

### Caso 1 — nivel básico

**Situación.** Un agente cobra la comisión de alta de once clientes en marzo y celebra su mejor trimestre. En junio, tres de ellos dejan de pagar y el proveedor descuenta la comisión de la liquidación.

**Decisión razonada.** El agente trató como consolidado un ingreso que estaba en periodo de reversión. Se corrige separando en su estado de resultados lo devengado de lo consolidado y provisionando la reversión esperada con la tasa histórica de baja temprana. Se acuerda con el proveedor un calendario de liquidación por escrito.

### Caso 2 — nivel intermedio

**Situación.** Un vendedor de Ruta Andina cierra dos contratos grandes el último día del trimestre y, cuando el nuevo trimestre trae una tasa de comisión mayor, aplaza sistemáticamente los cierres del último mes del periodo anterior.

**Decisión razonada.** Es sandbagging, no habilidad comercial. Se compara la distribución de cierres por día del periodo y la retención de esos clientes, y se rediseña el incentivo con un único tramo por cohorte de seis meses y bonificación sobre retención. No se acusa a nadie sin datos: se mide primero el patrón.

### Caso 3 — nivel avanzado

**Situación.** El proveedor propone suprimir la comisión de renovación y compensar subiendo la comisión de alta en cinco puntos. Ruta Andina observa que gran parte de su trabajo es precisamente renovar, y su canal de referidos tiene retención de 85 %.

**Decisión razonada.** Se evalúa con el modelo de cartera: se compara el ingreso esperado a cinco años en ambos esquemas con las retenciones medidas. Se acepta si el nuevo esquema da un ingreso equivalente con un riesgo de reversión conocido; si no, se contrapropone una renovación por actividad verificable. La decisión se documenta con los supuestos y su fecha de revisión.

## 🧯 Riesgos jurídicos, éticos, comerciales y reputacionales

- **Jurídico.** Una cláusula de reversión ilimitada o sin causa precisa puede ser cuestionada por abusiva o por desequilibrio entre las partes, y la calificación de la relación como laboral cambia las obligaciones del proveedor ([Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436)); el marco comercial es [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974). Si el cliente final es consumidor, la devolución y el retracto se rigen por [Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438).
- **Ético.** Diseñar un incentivo que se sabe que empuja a cerrar clientes que no pagarán, o ocultar al cliente que la devolución afecta la comisión del vendedor, traslada el riesgo a quien no puede evaluarlo.
- **Comercial.** Escalar un canal sin medir retención y payback financia pérdidas con la caja de la comisión de alta y deja un pasivo de reversión que aparece meses después.
- **Reputacional.** Una liquidación que se corrige mes a mes por disputas de reversión desgasta la relación con el proveedor y con el equipo, y una práctica de cierres de baja calidad daña la marca de ambos.
- **Financiero.** Consumir como caja libre una comisión sujeta a reversión deja a la empresa sin liquidez cuando el proveedor compensa contra pagos futuros.

## 🔬 Laboratorio

El laboratorio asociado es [Análisis de rentabilidad de una representación](labs/lab-03-analisis-de-rentabilidad-de-una-representacion.md). Entrega: Informe de una página con la contribución por cliente, la contribución total, la sensibilidad a un cambio de comisión de ±2 puntos y una recomendación.

## ✍️ Ejercicios

1. Rehace el ejemplo resuelto cambiando el periodo de gracia a 120 días con reversión de 100 % y de ahí a 240 con 50 %. Indica cómo cambia la reversión de D y de F y cuál es la comisión neta.
2. Modifica el ejemplo para que G cancele tras el mes 4 en lugar de recibir una nota de crédito. Calcula la reversión y compara con el caso original.
3. Con los datos de la cartera, calcula la retención de logos y la retención de ingresos al mes 6. Explica por qué difieren y cuál de las dos oculta más.
4. Calcula payback y LTV/CAC del canal de ferias si el gasto baja a 3.000 y la retención sube a 78 %. Indica cuál de los dos cambios aporta más y por qué.
5. Diseña un esquema de bonificación trimestral que premie retención a seis meses en lugar de volumen de cierres y enumera tres formas en que podría manipularse.
6. Escribe una cláusula de reversión con tres tramos, tres causas excluidas y el plazo del proveedor para reclamar, y señala qué parte conviene contrastar con asesoría jurídica.
7. Ejecuta el código del laboratorio, cambia dos parámetros y explica en un párrafo qué decisión comercial cambiaría con el nuevo resultado.

## ⚠️ Errores habituales

- **Reconocer como ingreso la comisión de alta el día de la firma.** Separa devengado, cobrado y consolidado, y provisiona la reversión esperada.
- **Proyectar la cartera sin bajas ni devoluciones.** Aplica la retención observada por cohorte, no la meta comercial.
- **Medir sólo retención de logos.** Mide también retención neta de ingresos para ver pérdidas en clientes grandes.
- **Repartir gastos compartidos con el criterio que mejor trata al canal favorito.** Fija un criterio escrito y estable y revísalo una vez al año.
- **Calcular LTV con una vida de diez años sin sustento.** Usa 1/(1 − retención) con tope contractual y revisa con datos reales.
- **Pagar bonificación por volumen sin verificar pago y permanencia.** Condiciona el bono a clientes vigentes y cobrados a los 90 o 180 días.
- **Ignorar los gastos de preventa y el costo de esperar el pago.** Incluye tiempo de especialistas y costo financiero en el margen de contribución.

## ✅ Evaluación

**Rúbrica.**

| Criterio | Peso | Evidencia de logro |
|---|---|---|
| Cálculo de la comisión neta | 30 % | aplica alta, recurrente, nota de crédito y reversión por tramos con cifras verificables a mano |
| Rentabilidad por cliente y canal | 30 % | obtiene contribución, CAC, payback y LTV/CAC y los interpreta con la retención |
| Diseño de incentivos y reversión | 25 % | justifica cada tramo y detecta gaming, sandbagging y churn oculto |
| Reproducibilidad y límites | 15 % | documenta supuestos, fuentes, fecha de corte y límites de los datos |

**Preguntas de comprobación.**

1. ¿Qué diferencia hay entre devengar, cobrar y consolidar una comisión y por qué importa para el estado de resultados del intermediario?
2. ¿Qué causa económica justifica reversión total en los primeros 90 días y parcial después?
3. ¿Por qué el margen de contribución es mejor guía de inversión que la utilidad después de costos generales?
4. ¿Qué muestra la relación LTV/CAC que no muestra el margen de contribución?
5. ¿Cómo se distingue un buen cierre de fin de periodo de un caso de sandbagging, con qué datos?
6. ¿Qué lección del caso de 2016 se aplica a un intermediario pequeño y cuál no?

## 🌐 Glosario bilingüe

| Español | English | Definición |
|---|---|---|
| comisión de alta | activation commission | pago único por conseguir y activar un cliente, expuesto a reversión temprana |
| ingreso recurrente mensual | monthly recurring revenue (MRR) | facturación repetida mensual atribuible a los clientes vigentes |
| reversión de comisión | commission clawback | devolución de una comisión pagada cuando el negocio se cae dentro de la ventana pactada |
| periodo de gracia | grace period | ventana inicial con reversión nula o parcial que reparte el riesgo entre las partes |
| margen de contribución | contribution margin | ingreso neto menos gastos comerciales atribuibles |
| costo de adquisición de cliente | customer acquisition cost (CAC) | gasto total de captar un cliente dividido por clientes captados |
| valor de vida del cliente | customer lifetime value (LTV) | ingreso neto esperado durante la permanencia del cliente |
| retención neta de ingresos | net revenue retention | ingresos de una cohorte hoy sobre sus ingresos iniciales, incluyendo bajas y expansión |
| sandbagging | sandbagging | retraso deliberado de cierres para caer en un periodo con umbral o tasa más favorable |

## 🔗 Programas hermanos

Esta clase no reproduce la teoría que pertenece a otros programas del ecosistema; la remite:

- **finance-and-banking-evolution-program.** valor del dinero en el tiempo, descuento de flujos y matemática financiera de los pagos diferidos
- **integral-legal-studies-program.** naturaleza jurídica de la comisión, cláusulas penales y de reversión y su exigibilidad
- **commerce-operating-system.** operación de pedidos, liquidación y conciliación entre proveedor, intermediario y cliente

## 🇨🇱 Contexto chileno

La norma manda sobre el material pedagógico. Antes de aplicar cualquier recomendación en una operación real, contrasta su texto vigente:

- [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974) — *Código de Comercio* (Ministerio de Justicia): mandato comercial, comisión mercantil y actos de comercio.
- [Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438) — *Establece normas sobre protección de los derechos de los consumidores* (Ministerio de Economía, Fomento y Reconstrucción): derechos del consumidor, publicidad engañosa, información y garantías.
- [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436) — *Fija el texto refundido, coordinado y sistematizado del Código del Trabajo* (Ministerio del Trabajo y Previsión Social): deber de protección eficaz de la vida y salud de quienes trabajan.

## 🧭 Síntesis y puente con otras clases

Un ingreso no es una ganancia: entre ambos están las reversiones, los gastos y el tiempo. Esta clase enseña a medir rentabilidad por cliente y por canal, a tratar el ingreso recurrente con prudencia y a anticipar el costo de las devoluciones. Se apoya en la clase 06, que define cómo se calcula la comisión, y prepara la clase 08, donde esa información decide a qué clientes y proveedores dedicar el tiempo. El hallazgo más frecuente de estos análisis es incómodo y útil: un cliente que parece grande puede costar más de lo que deja. La decisión que sigue no es automática; pasa por preguntarse si el costo de servicio se puede bajar antes de dejar al cliente. Conviene repetir el análisis cada trimestre, porque la rentabilidad por cliente cambia con las renovaciones y con el costo del tiempo dedicado.

## 📗 Referencias verificables

- Andris A. Zoltners, Prabhakant Sinha y Sally E. Lorimer — [*The Complete Guide to Sales Force Incentive Compensation*](https://openlibrary.org/isbn/9780814473245) (2006) · ISBN 9780814473245 — **aporta a esta clase:** los efectos no deseados que produce cada estructura de incentivo. **Dónde buscarlo:** los capítulos sobre diseño de planes de compensación. **Acceso:** comprar o biblioteca.
- Michael C. Jensen y William H. Meckling — [*Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure (Journal of Financial Economics)*](https://doi.org/10.1016/0304-405X(76)90026-X) (1976) · DOI 10.1016/0304-405X(76)90026-X — **aporta a esta clase:** quien delega en un agente asume costos de agencia —vigilancia del principal, garantías del agente y pérdida residual— porque los intereses de ambos no coinciden. **Dónde buscarlo:** las secciones donde el artículo define la relación de agencia y descompone sus costos. **Acceso:** acceso limitado.
- Consumer Financial Protection Bureau (CFPB) — [*Wells Fargo Bank, N.A. (acción de cumplimiento 2016-CFPB-0015)*](https://www.consumerfinance.gov/policy-compliance/enforcement/actions/wells-fargo-bank-2016/) (2016) · fuente primaria — **aporta a esta clase:** metas de venta e incentivos de compensación mal supervisados llevaron a empleados a abrir cuentas que los clientes podían no haber autorizado, con multa y restitución. **Dónde buscarlo:** la ficha de la acción de cumplimiento contra Wells Fargo y las declaraciones del director de la CFPB. **Acceso:** gratis.
- Nick Mehta, Dan Steinman y Lincoln Murphy — [*Customer Success*](https://openlibrary.org/isbn/9781119168294) (2016) · ISBN 9781119168294 — **aporta a esta clase:** el puntaje de salud construido con uso, resultado y relación, validado contra bajas. **Dónde buscarlo:** los capítulos sobre health score. **Acceso:** comprar o biblioteca.

> Las obras se citan, no se reproducen. Si la idea no está donde se indica, corresponde reportarlo como error del material. No se citan números de página porque cambian entre ediciones.

[⬅ Anterior](clase-06-comisiones-margenes-honorarios-y-success-fees.md) · [Especialización](README.md) · [Siguiente ➡](clase-08-captacion-seleccion-de-proveedores-propuestas-y-crm.md)
