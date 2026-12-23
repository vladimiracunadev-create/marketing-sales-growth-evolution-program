# Clase 06 — Comisiones, márgenes, honorarios, retainers y success fees

Clase 6 de 12 de la especialización [Intermediación comercial, representación, distribución y venta especializada](README.md). Nivel de dominio: **3 · Operación**. Dura unos 180 minutos más el laboratorio asociado. Se cursa como ruta transversal y puede leerse antes de la ampliación de la clase anfitriona 23.05.

[⬅ Anterior](clase-05-marketplaces-referidos-afiliacion-y-servicios-tecnologicos.md) · [Especialización](README.md) · [Siguiente ➡](clase-07-recurrencia-reversion-gastos-y-rentabilidad-por-canal.md)

## 🎯 Propósito

La remuneración de un intermediario es un contrato de incentivos disfrazado de tarifa: define qué conducta se premia, qué riesgo se reparte y cuánto del resultado se comparte. Esta clase enseña las seis formas básicas de pagar (comisión fija, comisión porcentual, comisión escalonada, margen de intermediación, honorarios y retainers, y success fees), el cálculo de cada una con ejercicios reproducibles, y los incentivos que cada una crea, buenos y malos. La conclusión práctica es doble: no existe la forma de pago «correcta» sino la que alinea el interés de quien paga, de quien cobra y del cliente final; y todo plan debe probarse contra casos de borde antes de usarlo, porque los cambios de tramo y las reglas de devengo son los lugares donde se esconden los incentivos dañinos.

**Pregunta que responde la clase.** ¿Cómo se debe pagar a quien intermedia para que le convenga hacer lo que también le conviene al cliente y a quien lo contrata, y cuánto necesita ganar para que su actividad sea sostenible?

## 🧭 Agenda sugerida (180 minutos)

- **0–25 min.** Lee las definiciones y los conceptos; comprueba que puedes explicar cada uno con un ejemplo propio.
- **25–75 min.** Estudia los fundamentos y las distinciones: anota qué afirmación cambiaría una decisión en tu práctica.
- **75–110 min.** Sigue el método paso a paso sobre los ejemplos resueltos, sin mirar la resolución, y compara.
- **110–150 min.** Resuelve los casos progresivos y justifica cada decisión con la matriz.
- **150–180 min.** Responde las preguntas de comprobación sin volver al texto y empieza el laboratorio 02.

### Resultados de aprendizaje

- calcular comisiones fijas, porcentuales, escalonadas marginales y retroactivas con casos de borde.
- distinguir comisión, margen de intermediación, honorario, retainer y success fee por base de cálculo, riesgo y devengo.
- estimar el punto de equilibrio y la probabilidad de éxito necesaria para que un esquema de honorarios variable sea rentable.
- implementar un motor de comisiones reproducible y probarlo con pruebas automáticas.
- detectar incentivos que premian conductas contrarias al interés del cliente y rediseñar el plan.

## 🧠 Modelo mental

[![Modelo mental de la clase 06: Comisiones, márgenes, honorarios, retainers y success fees](modelos/modelo-06.svg)](modelos/modelo-06.svg)

El diagrama se construye con el método y los conceptos de esta clase. Las insignias **↔ n** indican en qué pasos se usa el vocabulario de cada concepto. Descripción textual del método:

1. Definir el resultado que se quiere premiar y la conducta que se quiere evitar, y escribir ambos en lenguaje verificable
2. Elegir la base de cálculo (precio neto, margen, cobro efectivo) y el momento de devengo
3. Elegir la forma de pago (fija, porcentual, escalonada, margen, honorario, retainer o success fee) según observabilidad, riesgo y control
4. Construir una hoja o un motor con las reglas y probarlo con casos de borde: justo antes y después de cada umbral, devoluciones, descuentos y cancelaciones
5. Simular a un agente que maximiza su pago sin escrúpulos y registrar qué conductas dañinas aparecen
6. Agregar controles: reversión, retención, topes, requisitos de calidad y auditoría de operaciones
7. Calcular el punto de equilibrio del intermediario y la probabilidad de éxito necesaria en esquemas contingentes
8. Documentar el plan por escrito, comunicar ejemplos numéricos y fijar fecha de revisión

## 🔤 Definiciones

**Definición simple.** Pagar a un intermediario es decidir qué se premia: el esfuerzo, el resultado o el volumen, y quién carga con el riesgo si no hay venta.

**Definición formal.** La remuneración de un intermediario es el conjunto de reglas que determinan el monto, la base de cálculo, el momento de devengo y las condiciones de reversión de los pagos que recibe por su actividad. Se analiza como un problema de agencia: el pagador (principal) no observa por completo el esfuerzo ni las condiciones del intermediario (agente), por lo que diseña un contrato que reparte riesgo y alinea intereses, y cuyo costo de medición y de conductas oportunistas debe compararse con el beneficio de la alineación.

## 🧩 Conceptos centrales

| Concepto | Definición operacional |
|---|---|
| comisión fija | monto invariable por operación concluida, independiente de su valor |
| comisión porcentual | porcentaje aplicado a una base definida: precio neto, margen o valor cobrado |
| comisión escalonada | porcentaje que varía según tramos de ventas, que puede aplicarse sólo al excedente (marginal) o a todo el volumen (retroactiva) |
| margen de intermediación | diferencia entre el precio al que el intermediario compra y el que vende, que remunera su capital y su riesgo |
| honorario | pago por tiempo, proyecto o servicio, independiente del resultado comercial |
| retainer | pago periódico que reserva capacidad o disponibilidad del intermediario durante un período |
| success fee | pago contingente a que ocurra un resultado definido, como la firma o el cobro de un contrato |
| devengo | momento en que nace el derecho a cobrar: firma, entrega, facturación o cobro efectivo |
| reversión (clawback) | devolución de comisiones cuando la venta se cancela, se devuelve o no se cobra |

## 📖 Fundamentos

Pagar a un tercero para que venda es delegar una parte del trabajo y una parte de la decisión. El que delega, el principal, no puede observar todo lo que el agente hace ni todo lo que el mercado le impide lograr, y el agente tiene intereses propios: cobrar más con menos esfuerzo, evitar riesgo, cuidar su relación con clientes. El costo de ese desajuste, medición más incentivos más pérdida residual, es el costo de agencia, y todo esquema de pago se evalúa por cuánto lo reduce. De ahí sale una regla de diseño: pagar por aquello que se quiere obtener, siempre que se pueda medir sin trampas, y compartir el riesgo con quien mejor pueda soportarlo.

La elección entre pagar por conducta o por resultado depende de cuatro condiciones. Si la conducta es observable y el resultado depende de factores ajenos al agente, conviene pagar por horas o por actividad. Si el resultado es medible y depende sobre todo del esfuerzo del agente, conviene pagar por resultado. Si el agente es muy averso al riesgo, el pago por resultado puro exige una prima mayor para compensarlo. Si la tarea es repetitiva y programable, la conducta se controla con facilidad. Un intermediario independiente con muchos clientes diversifica el riesgo mejor que uno con un solo principal; un vendedor de un único producto ante un mercado volátil necesita una base fija. Las formas híbridas suelen ser el punto de equilibrio razonable.

La comisión porcentual es la forma más usada y la más engañosa si no se define la base. Una comisión de 8 % puede aplicarse sobre el precio de lista, sobre el precio neto tras descuentos, sobre el margen bruto o sobre lo efectivamente cobrado. Cada base crea una conducta distinta: sobre el precio de lista, el agente puede otorgar descuentos que no le cuestan; sobre el margen, tiene interés en proteger el precio; sobre lo cobrado, se interesa en la calidad del cliente. También importa el devengo: si se paga a la firma, se fomenta cerrar sin importar el cumplimiento; si se paga al cobro, el agente soporta el riesgo de mora y puede preferir clientes de mejor perfil. Cada regla debe estar escrita antes de la primera venta.

La comisión fija por operación tiene virtudes de simplicidad y claridad, y defectos de ceguera al valor: pagar lo mismo por una venta pequeña que por una grande lleva a privilegiar la que cuesta menos esfuerzo. Se emplea cuando las operaciones son homogéneas (apertura de una cuenta, derivación de un lead calificado) o cuando el objetivo es pagar por una acción verificable y no por el monto. Para evitar el efecto de volumen vacío, se combina con requisitos de calidad: el pago ocurre sólo si el cliente se mantiene activo durante un plazo, si el lead cumple criterios y si no hay cancelación. La comisión fija es la que más fácilmente se abusa cuando no existe una definición clara de qué es una operación válida.

La comisión escalonada premia el volumen con tasas crecientes y se presenta de dos maneras que parecen iguales y no lo son. En la modalidad marginal, cada tramo aplica sólo al excedente sobre el umbral anterior; el pago crece de forma continua. En la modalidad retroactiva, al cruzar un umbral la nueva tasa se aplica a todo el volumen del período; el pago da un salto. Con retroactiva, la última venta que cruza el umbral vale muchas veces su monto, y el agente tiene un incentivo enorme a adelantar ventas, a comprometer descuentos y a forzar cierres al final del período. La marginal elimina el salto pero conserva el incentivo al volumen. Los aceleradores y los topes cambian el comportamiento al cierre del período y deben probarse antes de implementarse.

El margen de intermediación es una forma distinta de ganar: el intermediario compra, asume el inventario y el riesgo de crédito y vende con un diferencial. Se mide como margen sobre el precio de venta (diferencial dividido por precio de venta) o como recargo sobre costo (diferencial dividido por costo), y debe distinguirse de una comisión, en la que el intermediario no es propietario ni asume el riesgo de la mercadería. Un corredor que compra a 80 y vende a 92 gana 12, un margen de 13,0 % sobre el precio de venta y un recargo de 15,0 % sobre el costo. Ese diferencial remunera capital, riesgo, logística y conocimiento. Cuando el cliente no sabe cuánto es, la transparencia es una decisión ética; cuando la regulación la exige, es una obligación.

Los honorarios y los retainers pagan tiempo y disponibilidad. El honorario por hora o por proyecto da ingresos previsibles pero no alinea con el resultado y puede incentivar la extensión del trabajo; se corrige con alcances claros, entregables, topes y revisiones. El retainer reserva capacidad: el cliente paga una suma periódica para contar con el intermediario durante un plazo, sin que haya venta. Es razonable cuando el cliente demanda disponibilidad, conocimiento acumulado o exclusividad, y exige definir qué cubre (horas, reuniones, informes), qué no cubre y cómo se imputa contra otros pagos. Un retainer sin alcance es un cheque en blanco para una parte y una fuente de frustración para la otra, y la discusión posterior suele versar sobre qué estaba incluido.

El success fee paga sólo si ocurre un hecho definido: la firma de un contrato, la adjudicación de una licitación, el cobro de una deuda, el cierre de una financiación. Alinea intereses con el pagador, porque el intermediario cobra si el cliente gana, y traslada el riesgo al intermediario, que debe cubrir con los casos exitosos el costo de los fallidos. Por eso es más caro en porcentaje que una comisión de cartera estable. Exige definir con precisión el evento, el valor sobre el cual se calcula, la duración de la exclusividad y la cola (si el pago se debe cuando el negocio se cierra luego del término por contactos originados durante el contrato). Un success fee mal definido produce disputas sobre causalidad, y uno muy alto puede inducir a cerrar a cualquier costo.

Los esquemas de pago no existen en un vacío legal. La comisión mercantil y el mandato tienen reglas propias en el derecho comercial, que se enseñan en la clase 03 y se contrastan con el [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974); si la relación se parece a una dependencia, con subordinación, horario, exclusividad de hecho y control, el derecho laboral puede calificarla de otro modo que el contrato, y las remuneraciones variables forman parte de las reglas del [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436). La calificación depende de los hechos y no del título que se le ponga. En productos financieros y seguros, la comisión puede tener reglas de divulgación y de conducta del intermediario. Todas estas restricciones se enseñan como condiciones de diseño y se derivan al programa de estudios jurídicos.

Los incentivos inadecuados son la causa más frecuente de conductas dañinas en ventas. Cuotas inalcanzables empujan a mentir sobre el producto o a abrir clientes que no lo necesitan; premios sin reversión pagan ventas que se cancelan; metas de volumen debilitan el cuidado del precio; comisiones altas por un producto de baja conveniencia para el cliente inducen a recomendarlo siempre. El caso del banco Wells Fargo, sancionado por la agencia de protección financiera de Estados Unidos en 2016 por cuentas abiertas sin autorización en un entorno de metas de venta exigentes, ilustra lo que ocurre cuando la meta se persigue por encima del interés del cliente. Un plan se prueba preguntando: ¿qué haría una persona racional, sin escrúpulos, para maximizar su pago? Si eso daña al cliente, el plan está mal diseñado.

### Distinciones que evitan errores

- **Comisión no es margen.** la comisión remunera una gestión por cuenta de otro sin propiedad de la mercadería; el margen remunera la reventa con capital y riesgo propios
- **Margen sobre precio no es recargo sobre costo.** un diferencial de 12 sobre un precio de 92 es 13,0 % de margen y 15,0 % de recargo sobre el costo de 80
- **Marginal no es retroactiva.** en la marginal cada tasa aplica sólo al tramo; en la retroactiva la tasa alcanzada rige sobre todo el volumen y genera saltos
- **Retainer no es honorario por hora.** el retainer paga disponibilidad con alcance acordado; el honorario por hora paga tiempo efectivamente trabajado
- **Success fee no es comisión.** el success fee depende de un evento definido y se pacta con riesgo para el intermediario; la comisión puede devengarse por operación o por cartera
- **Devengo no es cobro.** el derecho a comisión puede nacer a la firma, pero el pago puede diferirse hasta el cobro efectivo del cliente
- **Incentivo no es motivación.** el incentivo es la regla que alinea el pago con la conducta; la motivación es la disposición de la persona, y ninguna sustituye a la otra

## 🛠️ Método paso a paso

1. definir el resultado que se quiere premiar y la conducta que se quiere evitar, y escribir ambos en lenguaje verificable.
2. elegir la base de cálculo (precio neto, margen, cobro efectivo) y el momento de devengo.
3. elegir la forma de pago (fija, porcentual, escalonada, margen, honorario, retainer o success fee) según observabilidad, riesgo y control.
4. construir una hoja o un motor con las reglas y probarlo con casos de borde: justo antes y después de cada umbral, devoluciones, descuentos y cancelaciones.
5. simular a un agente que maximiza su pago sin escrúpulos y registrar qué conductas dañinas aparecen.
6. agregar controles: reversión, retención, topes, requisitos de calidad y auditoría de operaciones.
7. calcular el punto de equilibrio del intermediario y la probabilidad de éxito necesaria en esquemas contingentes.
8. documentar el plan por escrito, comunicar ejemplos numéricos y fijar fecha de revisión.

## ⚖️ Matriz de decisión

La forma de pago adecuada depende de qué se puede observar y de quién soporta mejor el riesgo. La matriz resume las combinaciones más comunes.

| Situación | Decisión | Condición que la sostiene | Si falla |
|---|---|---|---|
| Operaciones homogéneas con calidad verificable | comisión fija con requisitos de calidad | existe definición de operación válida y plazo de permanencia | se premia el volumen vacío y se abren clientes sin necesidad |
| Ventas de distinto valor y ciclo estable | comisión porcentual sobre precio neto cobrado | la base y el devengo están escritos | descuentos excesivos o ventas que no se cobran |
| Se busca estimular un salto de volumen | escalonada marginal con tope y acelerador probado | se simularon los bordes de cada tramo | adelantar o diferir ventas al cierre del período |
| El intermediario compra y vende con capital propio | margen de intermediación declarado | el diferencial cubre capital, riesgo y logística | margen insuficiente o margen oculto al cliente |
| Se requiere disponibilidad más que ventas inmediatas | retainer con alcance y entregables | se definen horas, informes y qué no cubre | disputa sobre qué estaba incluido |
| El resultado es discreto y valioso, con riesgo alto | retainer reducido más success fee | evento, base y cola definidos | cierre forzado o disputa de causalidad |
| La comisión empuja a recomendar un producto de baja conveniencia | estructura neutra y revisión de conflicto | se divulga el pago y se comparan alternativas | daño al cliente y sanción regulatoria |

## 🧮 Ejemplo resuelto

**Enunciado.** Datos sintéticos de Ruta Andina SpA. Un agente independiente vende suscripciones y contratos anuales de la plataforma y cobra una comisión escalonada sobre ventas netas del trimestre: 5 % hasta CLP 20.000.000; 8 % entre 20.000.001 y 50.000.000; 12 % sobre lo que exceda CLP 50.000.000 (modalidad marginal). Se compara con una versión retroactiva en la que la tasa del tramo alcanzado se aplica a todo el volumen. Se pide la comisión con ventas de CLP 49.000.000, 50.000.000, 50.100.000 y 60.000.000 en ambas modalidades.

**Resolución.**

1. Marginal con 60.000.000: 20.000.000 × 5 % = 1.000.000; 30.000.000 × 8 % = 2.400.000; 10.000.000 × 12 % = 1.200.000. Total 4.600.000, una tasa efectiva de 7,67 %.
2. Retroactiva con 60.000.000: 60.000.000 × 12 % = 7.200.000. La diferencia con la marginal es 2.600.000.
3. Marginal con 49.000.000: 1.000.000 + 29.000.000 × 8 % = 1.000.000 + 2.320.000 = 3.320.000. Retroactiva con 49.000.000 (tramo 2): 49.000.000 × 8 % = 3.920.000.
4. Con 50.000.000 exactos: marginal 1.000.000 + 2.400.000 = 3.400.000; retroactiva 50.000.000 × 8 % = 4.000.000 (el tramo alcanzado sigue siendo el segundo).
5. Con 50.100.000: marginal 3.400.000 + 100.000 × 12 % = 3.412.000, un aumento de 12.000 por 100.000 de ventas adicionales. Retroactiva 50.100.000 × 12 % = 6.012.000, un aumento de 2.012.000.
6. Esa venta marginal de CLP 100.000 vale CLP 2.012.000 de comisión en la retroactiva: más de 20 veces su monto. Un agente racional adelantará ventas del trimestre siguiente, otorgará descuentos de hasta 2.000.000 o presionará un cierre dudoso para cruzar el umbral.
7. En la modalidad marginal el incentivo a empujar existe, pero no hay salto: cada peso extra rinde la tasa del tramo.

**Resultado.** La escalonada marginal cuesta 2.600.000 menos que la retroactiva con ventas de 60.000.000 y elimina el salto de 2.012.000 en el umbral. Si se desea premiar la retención del volumen alto, se aplica un acelerador sobre ventas cobradas y una reversión de comisión por cancelaciones en 90 días. Datos sintéticos.

## 🧮 Segundo ejemplo resuelto

**Enunciado.** Un intermediario de servicios tecnológicos acompaña seis meses a un municipio en la contratación de licencias por CLP 90.000.000. Estima 150 horas de trabajo a un costo interno de CLP 20.000 por hora (CLP 3.000.000) y una probabilidad de éxito de 50 %. Evalúa tres esquemas. A: retainer de CLP 600.000 mensuales por seis meses, sin pago por éxito. B: retainer de CLP 250.000 mensuales más success fee de 2,5 % sobre el contrato. C: sólo success fee de 4 %. Se pide el ingreso esperado, el resultado esperado y la probabilidad de éxito necesaria para equilibrar en cada esquema.

**Resolución.**

1. Esquema A: ingreso 600.000 × 6 = 3.600.000 con certeza. Resultado = 3.600.000 − 3.000.000 = +600.000.
2. Esquema B: retainer 250.000 × 6 = 1.500.000; success fee 2,5 % × 90.000.000 = 2.250.000. Ingreso si hay éxito: 3.750.000; si no, 1.500.000.
3. Ingreso esperado de B: 1.500.000 + 0,5 × 2.250.000 = 2.625.000. Resultado esperado = 2.625.000 − 3.000.000 = −375.000.
4. Esquema C: success fee 4 % × 90.000.000 = 3.600.000 si hay éxito, 0 si no. Ingreso esperado = 0,5 × 3.600.000 = 1.800.000. Resultado esperado = −1.200.000.
5. Probabilidad de equilibrio en B: 1.500.000 + p × 2.250.000 = 3.000.000, luego p = 1.500.000 / 2.250.000 = 66,7 %.
6. Probabilidad de equilibrio en C: p × 3.600.000 = 3.000.000, luego p = 83,3 %.
7. Lectura del cliente: A es el más caro con certeza (3.600.000) pero no alinea al intermediario con el resultado; C sólo cuesta si hay éxito, pero a una tasa que un intermediario racional exigiría sólo si estima una probabilidad superior a 83 %.

**Resultado.** Con una probabilidad real de 50 %, sólo A es rentable para el intermediario; B exige una probabilidad de 66,7 % y C de 83,3 %. Un success fee puro de 4 % es insostenible con 50 % de probabilidad: pierde 1.200.000 por caso esperado. La decisión razonable es negociar un retainer que cubra costos fijos más un success fee con tope y evento definido. Datos sintéticos.

## 💻 Código reproducible

**Motor de comisiones escalonadas: marginal frente a retroactiva.** El motor implementa las dos modalidades y una reversión proporcional. Las aserciones fijan los casos de borde del ejemplo: el salto de 2.012.000 en la retroactiva frente a 12.000 en la marginal. La práctica correcta es escribir primero las pruebas de borde (justo antes, en y justo después de cada umbral), y luego el motor. Ese conjunto de pruebas es la mejor documentación de un plan de comisiones.

```python
TRAMOS = [(20_000_000, 0.05), (50_000_000, 0.08), (None, 0.12)]

def comision_marginal(ventas, tramos=TRAMOS):
    """Cada tasa se aplica sólo al excedente de su tramo."""
    total, piso = 0.0, 0
    for techo, tasa in tramos:
        tope = ventas if techo is None else min(ventas, techo)
        total += max(0, tope - piso) * tasa
        if techo is None or ventas <= techo:
            break
        piso = techo
    return round(total)

def comision_retroactiva(ventas, tramos=TRAMOS):
    """La tasa del tramo alcanzado se aplica a todo el volumen."""
    for techo, tasa in tramos:
        if techo is None or ventas <= techo:
            return round(ventas * tasa)

def revertir(comision, cancelado, total):
    """Reversión proporcional por ventas canceladas."""
    return round(comision * (1 - cancelado / total))

if __name__ == "__main__":
    for v in (49_000_000, 50_000_000, 50_100_000, 60_000_000):
        print(v, comision_marginal(v), comision_retroactiva(v))
    assert comision_marginal(60_000_000) == 4_600_000
    assert comision_retroactiva(60_000_000) == 7_200_000
    salto = comision_retroactiva(50_100_000) - comision_retroactiva(50_000_000)
    assert salto == 2_012_000
    assert comision_marginal(50_100_000) - comision_marginal(50_000_000) == 12_000
    assert revertir(4_600_000, 10_000_000, 60_000_000) == 3_833_333
```

## 📈 Casos progresivos

### Caso 1 — nivel básico

**Situación.** Un agente cobra 10 % sobre el precio de lista de un contrato anual. Para cerrar con rapidez ofrece 25 % de descuento, que sólo afecta el margen de la empresa.

**Decisión razonada.** La base de cálculo premia el descuento porque no cuesta nada al agente. Se cambia a comisión sobre precio neto cobrado y se condiciona el descuento a una autorización según la política de precios.

### Caso 2 — nivel intermedio

**Situación.** El plan retroactivo de un equipo comercial provoca que en el último día del trimestre se cierren 12 contratos con descuento y condiciones laxas. En el trimestre siguiente, la cancelación se duplica.

**Decisión razonada.** Se reemplaza por esquema marginal con acelerador sobre ventas cobradas y reversión a 90 días. Se miden cierres por día del trimestre y cancelación por cohorte para verificar que la conducta cambió.

### Caso 3 — nivel avanzado

**Situación.** Un intermediario de servicios cobra sólo success fee de 4 % y atiende 20 casos con probabilidad estimada de 40 %. Su costo por caso es CLP 2.800.000 y el contrato promedio vale CLP 70.000.000.

**Decisión razonada.** El ingreso esperado por caso es 0,4 × 0,04 × 70.000.000 = 1.120.000, inferior al costo de 2.800.000. La probabilidad de equilibrio es 2.800.000 / 2.800.000 = 100 %: el esquema es inviable. Se negocia retainer, se mejora la selección de casos o se sube la tasa.

### Caso 4 — nivel experto

**Situación.** Un banco paga a ejecutivos de cuentas una comisión mayor por colocar una tarjeta con costos altos que por una alternativa más barata y conveniente para el cliente, y lanza una meta mensual de 40 colocaciones por persona.

**Decisión razonada.** El incentivo premia lo que más rentabiliza al banco y no lo que más conviene al cliente, y la meta empuja a presionar. Se rediseña con comisión neutral entre alternativas comparables, requisito de comparación documentada, reversión por cancelaciones tempranas, auditoría de muestras y canal para que el ejecutivo rechace una colocación inconveniente sin penalización.

## 🧯 Riesgos jurídicos, éticos, comerciales y reputacionales

- **Jurídico.** Una comisión que oculta la relación laboral o que contradice las reglas de la comisión mercantil puede calificarse por los hechos; la remuneración variable y la exclusividad deben revisarse con el programa jurídico y el texto vigente del [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436) y del [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974).
- **Ético.** Un plan que premia vender lo que más paga y no lo que mejor conviene al cliente, o que castiga a quien rechaza una venta inconveniente, induce a engañar.
- **Comercial.** Una escala retroactiva o un pago por firma sin reversión generan descuentos, cierres forzados y cancelaciones que erosionan el margen y la calidad de la cartera.
- **Reputacional.** Un incidente por conductas inducidas por incentivos, como el que sancionó a un banco en 2016, daña a la organización completa y no sólo a quienes lo cometieron.
- **Financiero.** Un success fee puro con probabilidad real baja descapitaliza al intermediario; un retainer sin alcance crea pasivos de servicio no facturados.

## 🔬 Laboratorio

El laboratorio asociado es [Sistema de comisiones reproducible](labs/lab-02-sistema-de-comisiones-reproducible.md). Entrega: Archivo de reglas versionado, tabla de cálculo del mes con desglose, tres pruebas de borde y explicación de una página para el representante.

## ✍️ Ejercicios

1. Con el motor de la clase, calcula la comisión marginal y retroactiva para ventas de CLP 20.000.000, 20.000.001, 50.000.000 y 80.000.000. Explica cada salto.
2. Un corredor compra a CLP 140.000 y vende a CLP 161.000. Calcula el margen sobre precio y el recargo sobre costo, y explica qué base usar al negociar con el cliente.
3. Escribe cinco casos de prueba de borde para un plan de comisiones con reversión por cancelación en 60 días y devolución parcial.
4. Para un servicio de CLP 40.000.000, calcula el success fee necesario para un costo interno de CLP 2.400.000 y probabilidad de éxito de 30 %, 50 % y 70 %.
5. Compara honorario por hora, retainer y success fee para la preparación de una propuesta de licitación e indica el incentivo que crea cada uno.
6. Simula a un agente que maximiza su pago sin escrúpulos en el plan retroactivo y lista cuatro conductas dañinas que aparecerían. Propone un control para cada una.
7. Redacta una cláusula de devengo y de reversión de comisión para un contrato de agencia, con plazo, base y condiciones de retención.

## ⚠️ Errores habituales

- **Pagar comisión sobre el precio de lista.** Define la base como precio neto cobrado y exige autorización para los descuentos.
- **Usar escala retroactiva sin simular los bordes.** Prueba cada umbral y prefiere esquemas marginales con topes o aceleradores controlados.
- **Confundir margen sobre precio con recargo sobre costo.** Declara la base en cada negociación y en cada informe.
- **Fijar un retainer sin alcance.** Describe horas, entregables, informes, exclusiones e imputación contra otros pagos.
- **Aceptar un success fee sin evento ni cola definidos.** Escribe el evento, el valor base, la exclusividad y el plazo de cola.
- **Diseñar el plan sin pensar en cómo lo manipularía un agente sin escrúpulos.** Haz la simulación adversaria antes de lanzar y agrega controles y reversión.

## ✅ Evaluación

**Rúbrica.**

| Criterio | Peso | Evidencia de logro |
|---|---|---|
| Cálculo correcto | 30 % | obtiene comisiones, márgenes y probabilidades de equilibrio con la base correcta y los bordes verificados |
| Motor reproducible | 25 % | el código y las pruebas reproducen los casos de borde y son legibles |
| Análisis de incentivos | 25 % | identifica conductas dañinas y propone controles proporcionados |
| Marco jurídico y ético | 20 % | distingue relación mercantil y laboral, declara la base legal a contrastar y rechaza premiar conductas contra el cliente |

**Preguntas de comprobación.**

1. ¿Qué problema de agencia resuelve un esquema de remuneración y cómo se mide su costo?
2. ¿Cuándo conviene pagar por conducta y cuándo por resultado?
3. ¿Por qué una escala retroactiva genera un incentivo a adelantar ventas al cierre del período?
4. ¿Qué diferencia hay entre una comisión y un margen de intermediación en propiedad, riesgo y transparencia?
5. ¿Qué debe definirse en un success fee para evitar disputas de causalidad?
6. ¿Qué prueba permite detectar un incentivo inadecuado antes de lanzar un plan?
7. ¿Cuándo una relación pactada como mercantil puede calificarse de otro modo y quién debe revisarlo?

## 🌐 Glosario bilingüe

| Español | English | Definición |
|---|---|---|
| comisión escalonada | tiered commission | comisión cuya tasa varía según tramos de ventas |
| comisión retroactiva | retroactive tier | esquema en que la tasa alcanzada se aplica a todo el volumen |
| margen de intermediación | intermediation margin | diferencia entre precio de compra y de venta del intermediario |
| honorario | fee | pago por tiempo, proyecto o servicio sin relación directa con el resultado |
| anticipo de disponibilidad | retainer | pago periódico que reserva capacidad o disponibilidad del intermediario |
| honorario por éxito | success fee | pago contingente a un resultado definido |
| reversión de comisión | clawback | devolución de una comisión cuando la venta se cancela o no se cobra |
| costo de agencia | agency cost | pérdida que surge cuando el agente no actúa en el interés del principal |
| riesgo moral | moral hazard | cambio de conducta de una parte cuando no soporta íntegramente las consecuencias de sus actos |

## 🔗 Programas hermanos

Esta clase no reproduce la teoría que pertenece a otros programas del ecosistema; la remite:

- **finance-and-banking-evolution-program.** valor del dinero en el tiempo, costo de capital y valoración de flujos contingentes
- **integral-legal-studies-program.** calificación de la relación mercantil o laboral, comisión mercantil y reglas de remuneración
- **executive-leadership-founder-program.** diseño de incentivos, cultura de ventas y gobierno de las metas

## 🇨🇱 Contexto chileno

La norma manda sobre el material pedagógico. Antes de aplicar cualquier recomendación en una operación real, contrasta su texto vigente:

- [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974) — *Código de Comercio* (Ministerio de Justicia): mandato comercial, comisión mercantil y actos de comercio.
- [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436) — *Fija el texto refundido, coordinado y sistematizado del Código del Trabajo* (Ministerio del Trabajo y Previsión Social): deber de protección eficaz de la vida y salud de quienes trabajan.
- [Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438) — *Establece normas sobre protección de los derechos de los consumidores* (Ministerio de Economía, Fomento y Reconstrucción): derechos del consumidor, publicidad engañosa, información y garantías.

## 🧭 Síntesis y puente con otras clases

Las comisiones, los márgenes, los honorarios, los retainers y los success fees son maneras distintas de repartir el riesgo del resultado entre quien paga y quien vende. La clase convierte esa idea en ejercicios y en un sistema reproducible, y prepara la clase 07, donde se descuentan reversiones y gastos para llegar a la rentabilidad real. Se conecta con la clase 03, porque el modelo de pago es una cláusula, y con la clase 12, porque cada incentivo crea una conducta, y algunas conductas son indeseables. La pregunta para cualquier esquema de remuneración es qué comportamiento premia a las cuatro de la tarde de un viernes, cuando el cierre está en duda y la meta aprieta. Una buena práctica es simular cada esquema con las ventas de tres meses reales y mirar quién gana y quién pierde antes de publicarlo.

## 📗 Referencias verificables

- Michael C. Jensen y William H. Meckling — [*Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure (Journal of Financial Economics)*](https://doi.org/10.1016/0304-405X(76)90026-X) (1976) · DOI 10.1016/0304-405X(76)90026-X — **aporta a esta clase:** quien delega en un agente asume costos de agencia —vigilancia del principal, garantías del agente y pérdida residual— porque los intereses de ambos no coinciden. **Dónde buscarlo:** las secciones donde el artículo define la relación de agencia y descompone sus costos. **Acceso:** acceso limitado.
- Kathleen M. Eisenhardt — [*Agency Theory: An Assessment and Review (Academy of Management Review)*](https://doi.org/10.2307/258191) (1989) · DOI 10.2307/258191 — **aporta a esta clase:** el contrato entre principal y agente se elige entre pagar por comportamiento supervisado o por resultado, según la información disponible, el riesgo del agente y la incertidumbre del resultado. **Dónde buscarlo:** el apartado de propuestas sobre contratos basados en comportamiento y en resultados. **Acceso:** acceso limitado.
- Andris A. Zoltners, Prabhakant Sinha y Sally E. Lorimer — [*The Complete Guide to Sales Force Incentive Compensation*](https://openlibrary.org/isbn/9780814473245) (2006) · ISBN 9780814473245 — **aporta a esta clase:** los efectos no deseados que produce cada estructura de incentivo. **Dónde buscarlo:** los capítulos sobre diseño de planes de compensación. **Acceso:** comprar o biblioteca.
- Andris A. Zoltners, Prabhakant Sinha y Sally E. Lorimer — [*The Complete Guide to Sales Force Incentive Compensation*](https://openlibrary.org/isbn/9780814473245) (2006) · ISBN 9780814473245 — **aporta a esta clase:** los aceleradores y topes y su efecto sobre el comportamiento al final del periodo. **Dónde buscarlo:** los capítulos sobre mecánica del plan. **Acceso:** comprar o biblioteca.
- Consumer Financial Protection Bureau (CFPB) — [*Wells Fargo Bank, N.A. (acción de cumplimiento 2016-CFPB-0015)*](https://www.consumerfinance.gov/policy-compliance/enforcement/actions/wells-fargo-bank-2016/) (2016) · fuente primaria — **aporta a esta clase:** metas de venta e incentivos de compensación mal supervisados llevaron a empleados a abrir cuentas que los clientes podían no haber autorizado, con multa y restitución. **Dónde buscarlo:** la ficha de la acción de cumplimiento contra Wells Fargo y las declaraciones del director de la CFPB. **Acceso:** gratis.

> Las obras se citan, no se reproducen. Si la idea no está donde se indica, corresponde reportarlo como error del material. No se citan números de página porque cambian entre ediciones.

[⬅ Anterior](clase-05-marketplaces-referidos-afiliacion-y-servicios-tecnologicos.md) · [Especialización](README.md) · [Siguiente ➡](clase-07-recurrencia-reversion-gastos-y-rentabilidad-por-canal.md)
