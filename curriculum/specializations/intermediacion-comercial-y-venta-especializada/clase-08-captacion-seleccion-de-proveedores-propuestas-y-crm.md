# Clase 08 — Captación, calificación, selección de proveedores, propuestas, CRM y forecast del intermediario

Clase 8 de 12 de la especialización [Intermediación comercial, representación, distribución y venta especializada](README.md). Nivel de dominio: **3 · Operación**. Dura unos 180 minutos más el laboratorio asociado. Se cursa como ruta transversal y puede leerse antes de la ampliación de la clase anfitriona 16.07.

[⬅ Anterior](clase-07-recurrencia-reversion-gastos-y-rentabilidad-por-canal.md) · [Especialización](README.md) · [Siguiente ➡](clase-09-comercio-internacional-y-representacion-de-proveedores-extranjeros.md)

## 🎯 Propósito

El intermediario trabaja entre dos conjuntos de intereses, el de los proveedores que representa y el de los clientes que atiende, y su oficio es hacer que ambos se encuentren sin traicionar a ninguno. Eso exige operación: criterios explícitos para elegir qué representar, un embudo con etapas definidas, propuestas que describan con exactitud lo que el proveedor puede cumplir, un CRM que registre quién representa a quién y cuánta comisión está en juego, y un pronóstico calibrado con historia real. Esta clase entrega ese sistema como un conjunto de decisiones y datos, no como una lista de herramientas.

**Pregunta que responde la clase.** ¿Cómo organiza un intermediario su trabajo diario para elegir bien qué representa, a quién atiende, qué propone y cuánto puede esperar vender?

## 🧭 Agenda sugerida (180 minutos)

- **0–25 min.** Lee las definiciones y los conceptos; comprueba que puedes explicar cada uno con un ejemplo propio.
- **25–75 min.** Estudia los fundamentos y las distinciones: anota qué afirmación cambiaría una decisión en tu práctica.
- **75–110 min.** Sigue el método paso a paso sobre los ejemplos resueltos, sin mirar la resolución, y compara.
- **110–150 min.** Resuelve los casos progresivos y justifica cada decisión con la matriz.
- **150–180 min.** Responde las preguntas de comprobación sin volver al texto y empieza el laboratorio 04.

### Resultados de aprendizaje

- calificar oportunidades con criterios explícitos y descartar con justificación las que no convienen al intermediario ni al cliente.
- construir una matriz ponderada de selección de proveedores con criterios de veto y probar su sensibilidad a los pesos.
- diseñar el modelo de datos de un CRM de intermediación con proveedor, representado, cliente, oportunidad y comisión.
- calcular un forecast ponderado y calibrado por etapa y compararlo con el ingenuo para medir el sesgo.
- evaluar el desempeño de representantes y canales con indicadores que no premien conductas contrarias al cliente.

## 🧠 Modelo mental

[![Modelo mental de la clase 08: Captación, calificación, selección de proveedores, propuestas, CRM y forecast del intermediario](modelos/modelo-08.svg)](modelos/modelo-08.svg)

El diagrama se construye con el método y los conceptos de esta clase. Las insignias **↔ n** indican en qué pasos se usa el vocabulario de cada concepto. Descripción textual del método:

1. Definir el perfil de cliente ideal y los criterios de calificación con evidencia exigida para cada uno
2. Investigar el mercado con fuentes públicas y entrevistas, y resumir los supuestos en una página revisable
3. Evaluar proveedores con una matriz ponderada que incluya criterios de veto y prueba de sensibilidad
4. Registrar en el CRM proveedores, clientes, oportunidades, contratos y comisiones con sus relaciones
5. Elaborar la propuesta con alcance, supuestos, exclusiones y vigencia, verificando cada afirmación con documentos del proveedor
6. Gestionar el contrato y conciliar mensualmente la comisión esperada, la informada y la recibida
7. Calcular el forecast ponderado, calibrarlo con la tasa de cierre histórica y medir la cobertura del pipeline
8. Evaluar representantes y canales con indicadores de calidad y de volumen y decidir su continuidad

## 🔤 Definiciones

**Definición simple.** La operación del intermediario es el conjunto de reglas y registros con que decide qué representar, a quién atender y qué prometer, y con que sabe cuánto ha ganado y cuánto espera ganar.

**Definición formal.** La operación comercial de intermediación es el sistema de procesos, criterios de decisión y registros de datos mediante el cual un intermediario capta y califica oportunidades, selecciona y gestiona las representaciones que acepta, elabora propuestas ajustadas a las capacidades verificables del proveedor, administra los contratos y comisiones asociados, y pronostica ingresos con probabilidades calibradas por etapa, bajo restricciones contractuales, de protección de datos y de conducta frente al cliente.

## 🧩 Conceptos centrales

| Concepto | Definición operacional |
|---|---|
| calificación de oportunidades | evaluación sistemática de necesidad, capacidad de compra, urgencia, decisor y ajuste con el proveedor antes de dedicar tiempo |
| matriz ponderada de decisión | tabla que puntúa alternativas contra criterios con pesos y reglas de veto, y permite probar la sensibilidad |
| criterio de veto | condición mínima, como cumplimiento regulatorio, cuyo fallo elimina una alternativa sin importar su puntaje |
| propuesta | documento que describe qué se ofrece, a quién, bajo qué condiciones y con qué límites, ajustado a lo que el proveedor puede cumplir |
| modelo de datos del CRM | estructura de entidades y relaciones que registra proveedor, representado, cliente, oportunidad y comisión |
| forecast ponderado | suma de los montos esperados multiplicados por la probabilidad de cierre por etapa |
| calibración | ajuste de las probabilidades por etapa con la tasa de cierre histórica realmente observada |
| cobertura de pipeline | relación entre el valor total del embudo y la meta del periodo |
| evaluación de canales | comparación periódica de canales por rentabilidad, calidad de cartera, cumplimiento y riesgo |

## 📖 Fundamentos

Un intermediario no vende todo a todos. Su primera decisión operativa es qué representa, porque cada representación consume atención, reputación y, a menudo, exclusividad. Aceptar un proveedor equivale a prestarle la credibilidad que el intermediario ha construido con sus clientes, y por eso la selección no es una formalidad comercial sino una decisión de riesgo. Se evalúan la calidad del producto, la solidez del proveedor, las condiciones contractuales, la demanda real en el mercado local, el soporte posventa y el cumplimiento regulatorio. Las ofertas de representación más tentadoras suelen ser las que prometen alta comisión sobre productos con poca demanda o con riesgos que el intermediario no podrá gestionar. Por eso la selección se documenta y se revisa cuando cambian las condiciones del proveedor o del mercado.

La matriz ponderada de decisión ordena el juicio sin reemplazarlo. Cada criterio recibe un peso que refleja su importancia para el negocio; cada alternativa recibe un puntaje por criterio con una escala y una evidencia declaradas; el resultado es una suma ponderada. Su valor no es el número sino la discusión que fuerza: obliga a decir qué importa más y por qué. Su debilidad es que los pesos son decisiones, y un peso mal puesto cambia el ganador. Por eso se prueba la sensibilidad, moviendo los pesos en rangos razonables, y se incorporan criterios de veto que nunca se compensan con puntaje, como la existencia de sanciones o de incumplimientos regulatorios.

La calificación de oportunidades protege el recurso más escaso del intermediario, que es el tiempo. Calificar no es descartar sin criterio, sino preguntar en orden lo que determina si hay negocio: si existe una necesidad que el producto resuelve, si quien conversa puede decidir o influir, si hay presupuesto o acceso a él, si el momento es razonable y si el ajuste con el proveedor es real. Las metodologías de venta consultiva, como SPIN y los marcos de calificación de cuentas, comparten una disciplina: separar las preguntas de situación de las de problema, implicancia y necesidad, y no proponer antes de entender. La calificación honesta incluye decir al cliente que el producto no le conviene.

La investigación de mercado del intermediario es más acotada que la de una empresa grande, pero igual de necesaria. Responde cuatro preguntas: quién compra y por qué, quién compite y con qué condiciones, qué precio soporta el mercado y qué barreras de entrada existen, sean regulatorias, de certificación o de relaciones. Las fuentes combinan lo público, como estadísticas oficiales y registros, con lo conversacional, como entrevistas a clientes y distribuidores. Una investigación de tres semanas con diez entrevistas bien preguntadas suele ahorrar un año de representar un producto sin demanda. El resultado se resume en una página de supuestos que luego se contrasta con las ventas reales. La disciplina consiste en escribir primero las preguntas que se quiere responder y descartar los datos que no las responden.

La propuesta es el punto donde el intermediario más fácilmente compromete a otro. Describe lo que el proveedor puede cumplir, no lo que el intermediario desearía que cumpliera. Por eso incluye alcance, plazos, condiciones comerciales, supuestos, exclusiones y vigencia, y dice con claridad quién responde por qué: el proveedor por la entrega y garantías, el intermediario por la información que da y la gestión que realiza. Cualquier declaración sobre desempeño debe poder verificarse con documentos del proveedor. Un intermediario que promete plazos que no controla se convierte en fiador sin haberlo acordado, y la ley de consumo o las reglas de la competencia pueden tratar esa promesa como oferta obligatoria.

El modelo de datos de un CRM de intermediación difiere del de una empresa que vende un producto propio, porque hay una relación triangular. Existen proveedores, que otorgan la representación con territorio, exclusividad, vigencia y comisión; clientes, que son los compradores o usuarios; representados, que a veces son personas distintas del cliente, como en la venta B2B2C; oportunidades, que ligan un cliente con un producto de un proveedor a través de una etapa; y comisiones, que se devengan por oportunidad y evolucionan por reversión. Cada entidad tiene su propia historia: un cliente puede abrir oportunidades con varios proveedores sin que ninguno vea las de los otros, y esa restricción debe estar en el diseño, no sólo en la política.

La administración de contratos y el seguimiento de comisiones forman la parte menos visible y más financiera del trabajo. Cada contrato de representación tiene fechas de inicio y término, territorio, exclusividad, tasa, base de cálculo, calendario de liquidación y causales de reversión. Un CRM que no registra esos campos obliga a recordarlos, y la memoria es el peor sistema de control. El seguimiento de comisiones compara tres cifras que deben conciliar: lo que el intermediario espera por sus registros, lo que el proveedor informa en su liquidación y lo que efectivamente ingresa a la cuenta. Las diferencias se investigan mensualmente, mientras todavía existen los documentos de respaldo y los plazos de reclamo del contrato.

El forecast ponderado transforma el embudo en una expectativa numérica, pero sólo es útil si las probabilidades por etapa son calibradas. Si la regla de la empresa dice que una etapa tiene 60 % de cierre y el historial muestra que sólo cierra el 48 %, el pronóstico sobreestima por más de una cuarta parte. La calibración exige historia: el seguimiento de cada oportunidad por etapa y su resultado final. Cuando la muestra es pequeña, la prudencia recomienda declarar intervalos y no un punto, y complementar con la cobertura de pipeline, que compara el valor total del embudo con la meta. Una cobertura menor a lo que la historia exige es una alerta temprana más útil que cualquier promedio.

La gestión de representantes y la evaluación de canales cierran el ciclo. Cuando el intermediario crece, delega en subagentes, vendedores o socios, y el control cambia de naturaleza: debe verificar que el representante cumpla el código de conducta, use la información autorizada y no prometa lo que el proveedor no ofreció. Los indicadores de desempeño deben incluir calidad además de volumen: retención de los clientes captados, reclamos, devoluciones, cumplimiento de la documentación. Un canal que vende mucho y genera reclamos destruye valor, aunque su cifra de ventas sea alta. Revenue Operations aporta la mirada integral: unificar definiciones de etapas, fuentes de datos y métricas entre marketing, ventas y posventa para que todos hablen del mismo embudo.

### Distinciones que evitan errores

- **Calificar no es descartar.** calificar es ordenar el tiempo según el ajuste; descartar es la consecuencia de una evidencia, no un prejuicio
- **Propuesta no es cotización.** la cotización fija precio y condiciones; la propuesta incluye diagnóstico, alcance, supuestos y límites
- **Cliente no es representado.** el cliente compra; el representado es quien otorga el mandato o la representación, lo que cambia a quién se debe lealtad en cada decisión
- **Forecast no es meta.** la meta es lo que se quiere lograr; el forecast es lo que los datos hacen esperar
- **Pipeline no es ingreso.** el embudo contiene probabilidades; sólo la comisión cobrada y consolidada es ingreso
- **Evaluar un canal no es sólo medir ventas.** incluye retención, reclamos, cumplimiento y rentabilidad

## 🛠️ Método paso a paso

1. definir el perfil de cliente ideal y los criterios de calificación con evidencia exigida para cada uno.
2. investigar el mercado con fuentes públicas y entrevistas, y resumir los supuestos en una página revisable.
3. evaluar proveedores con una matriz ponderada que incluya criterios de veto y prueba de sensibilidad.
4. registrar en el CRM proveedores, clientes, oportunidades, contratos y comisiones con sus relaciones.
5. elaborar la propuesta con alcance, supuestos, exclusiones y vigencia, verificando cada afirmación con documentos del proveedor.
6. gestionar el contrato y conciliar mensualmente la comisión esperada, la informada y la recibida.
7. calcular el forecast ponderado, calibrarlo con la tasa de cierre histórica y medir la cobertura del pipeline.
8. evaluar representantes y canales con indicadores de calidad y de volumen y decidir su continuidad.

## ⚖️ Matriz de decisión

La operación se decide en puntos de bifurcación recurrentes. Esta matriz resume los más frecuentes y la evidencia que los sostiene.

| Situación | Decisión | Condición que la sostiene | Si falla |
|---|---|---|---|
| Un proveedor ofrece alta comisión pero baja evidencia de demanda | no representar o hacerlo con piloto acotado | se completó la investigación de mercado y la matriz | se pierde reputación con un producto que no se vende |
| Un proveedor falla un criterio de veto regulatorio | descartar aunque su puntaje sea el más alto | el criterio de veto está definido antes de evaluar | se absorbe el riesgo de un incumplimiento ajeno |
| Un cliente califica pero el producto no resuelve su problema | recomendar no comprar y dejar la puerta abierta | se diagnosticó necesidad con preguntas | una venta forzada genera reclamo y reversión |
| El forecast oficial supera lo que sugiere el historial | recalibrar probabilidades y reportar rango | hay al menos un año de oportunidades con etapa y resultado | se toman decisiones de gasto con ingresos que no llegan |
| La comisión informada por el proveedor no coincide con la esperada | reclamar con documentos dentro del plazo | el CRM guarda base de cálculo y fecha | el plazo de reclamo vence y se pierde el derecho |
| Un representante vende mucho pero acumula reclamos | pausar, auditar y corregir antes de pagar bonos | se miden reclamos por cliente captado | se premia una conducta que daña al proveedor y al cliente |
| Dos proveedores representados compiten por el mismo cliente | informar el conflicto y recomendar con criterio documentado | hay política de conflicto y registro de la recomendación | se pierde la confianza del cliente y de ambos proveedores |

## 🧮 Ejemplo resuelto

**Enunciado.** Ruta Andina SpA debe elegir entre tres proveedores sintéticos para representar equipos de embalaje en Chile: A, B y C. Los criterios y pesos son: comisión neta esperada 25 %, calidad y soporte 25 %, cumplimiento y reputación 20 %, condiciones contractuales 15 % y demanda en el mercado 15 %, con una escala de 1 a 5 y un veto si cumplimiento y reputación es menor que 3. Puntajes: A = 4, 3, 5, 3, 4; B = 5, 2, 3, 4, 5; C = 3, 5, 4, 2, 3. Calcula la puntuación ponderada, aplica el veto y prueba qué pasa si el peso de la comisión sube a 35 % y el de calidad baja a 15 %.

**Resolución.**

1. Se verifica que los pesos suman 100 %: 25 + 25 + 20 + 15 + 15 = 100.
2. A: 4 × 0,25 = 1,00; 3 × 0,25 = 0,75; 5 × 0,20 = 1,00; 3 × 0,15 = 0,45; 4 × 0,15 = 0,60. Total 3,80.
3. B: 5 × 0,25 = 1,25; 2 × 0,25 = 0,50; 3 × 0,20 = 0,60; 4 × 0,15 = 0,60; 5 × 0,15 = 0,75. Total 3,70.
4. C: 3 × 0,25 = 0,75; 5 × 0,25 = 1,25; 4 × 0,20 = 0,80; 2 × 0,15 = 0,30; 3 × 0,15 = 0,45. Total 3,55.
5. El veto exige cumplimiento y reputación de al menos 3. Los tres lo superan; B lo hace en el límite exacto, lo que se anota como alerta para una diligencia adicional.
6. Sensibilidad con comisión 35 % y calidad 15 %: A = 1,40 + 0,45 + 1,00 + 0,45 + 0,60 = 3,90; B = 1,75 + 0,30 + 0,60 + 0,60 + 0,75 = 4,00; C = 1,05 + 0,75 + 0,80 + 0,30 + 0,45 = 3,35.
7. El ordenamiento cambia: con los pesos originales gana A; con más peso en la comisión gana B, que es el proveedor con peor calidad y cumplimiento justo en el umbral.

**Resultado.** Con los pesos originales conviene representar a A (3,80 contra 3,70 y 3,55). Pero la diferencia entre A y B es de sólo 0,10, y bastó subir diez puntos el peso de la comisión para invertir el resultado. La conclusión operativa es doble: no se decide con una diferencia menor que la que producen los pesos razonables, y el peso de la comisión debe fijarse antes de ver los puntajes para que el interés del intermediario no elija al proveedor que más le conviene a costa del cliente. Se realiza diligencia adicional sobre A y B antes de firmar.

## 🧮 Segundo ejemplo resuelto

**Enunciado.** Ruta Andina tiene seis oportunidades abiertas (montos de comisión esperada en miles de pesos, datos sintéticos): 1 en etapa Calificada por 12.000; 2 en Propuesta por 8.000; 3 en Propuesta por 20.000; 4 en Negociación por 15.000; 5 en Negociación por 6.000; 6 en Cierre verbal por 10.000. La regla vigente asigna 10 %, 30 %, 60 % y 90 % de probabilidad por etapa. El historial de un año muestra que cierran realmente 7 %, 22 %, 48 % y 85 %. La meta del periodo es 40.000. Calcula forecast ingenuo, forecast calibrado, sesgo y cobertura.

**Resolución.**

1. Valor total del embudo: 12.000 + 8.000 + 20.000 + 15.000 + 6.000 + 10.000 = 71.000. Cobertura = 71.000 / 40.000 = 1,78 veces.
2. Forecast con probabilidades de la regla: 12.000 × 0,10 = 1.200; 8.000 × 0,30 = 2.400; 20.000 × 0,30 = 6.000; 15.000 × 0,60 = 9.000; 6.000 × 0,60 = 3.600; 10.000 × 0,90 = 9.000. Suma 31.200.
3. Forecast calibrado con el historial: 12.000 × 0,07 = 840; 8.000 × 0,22 = 1.760; 20.000 × 0,22 = 4.400; 15.000 × 0,48 = 7.200; 6.000 × 0,48 = 2.880; 10.000 × 0,85 = 8.500. Suma 25.580.
4. Sesgo de sobreestimación: 31.200 − 25.580 = 5.620, que equivale a 22,0 % del forecast calibrado.
5. Brecha contra la meta: 40.000 − 25.580 = 14.420. Con un cierre de 25.580, la meta se cumple sólo al 64 %.
6. Concentración: la oportunidad 3 pesa 20.000 de 71.000 (28 %). Si no cierra, el forecast calibrado baja 4.400.

**Resultado.** El pronóstico por regla de la empresa (31.200) sobreestima en 22 % lo que dice el historial (25.580), y ambos están por debajo de la meta de 40.000. La decisión no es cambiar la regla para que cuadre sino generar más oportunidades calificadas, porque con la tasa de cierre real una cobertura de 1,78 veces no alcanza para cubrir la meta. Se fija una cobertura objetivo con la fórmula meta ÷ tasa media de cierre ponderada, y se vigila la concentración en una oportunidad.

## 💻 Código reproducible

**Forecast ponderado calibrado y cobertura de pipeline.** El código calcula el forecast con la regla y con las tasas calibradas, el sesgo relativo, el cumplimiento de la meta y el embudo que haría falta si se mantiene la tasa media actual. Es deliberadamente corto: el valor está en separar las probabilidades supuestas de las observadas. Al reemplazar el historial por el del propio negocio y alimentar las oportunidades desde el CRM, el mismo cálculo se convierte en el tablero semanal de pronóstico.

```python
etapas = ["Calificada", "Propuesta", "Negociación", "Cierre verbal"]
regla = dict(zip(etapas, [0.10, 0.30, 0.60, 0.90]))
historial = dict(zip(etapas, [0.07, 0.22, 0.48, 0.85]))
oportunidades = [
    (1, "Calificada", 12000), (2, "Propuesta", 8000), (3, "Propuesta", 20000),
    (4, "Negociación", 15000), (5, "Negociación", 6000), (6, "Cierre verbal", 10000),
]
META = 40000

def forecast(prob):
    return sum(monto * prob[etapa] for _, etapa, monto in oportunidades)

total = sum(m for _, _, m in oportunidades)
ingenuo, calibrado = forecast(regla), forecast(historial)
print("embudo", total, "cobertura", round(total / META, 3))
print("ingenuo", round(ingenuo), "calibrado", round(calibrado))
print("sesgo %", round(100 * (ingenuo - calibrado) / calibrado, 1))
print("cumplimiento de meta %", round(100 * calibrado / META))

tasa_media = calibrado / total
print("embudo necesario", round(META / tasa_media))
mayor = max(oportunidades, key=lambda o: o[2] * historial[o[1]])
print("mayor aporte", mayor[0], round(mayor[2] * historial[mayor[1]]))
```

## 📈 Casos progresivos

### Caso 1 — nivel básico

**Situación.** Un empresario llega con un contrato de representación de un fabricante extranjero que ofrece 15 % de comisión y exclusividad de todo el país. No hay datos de demanda ni referencias de otros representantes.

**Decisión razonada.** No se firma todavía. Se aplica la matriz con veto, se piden referencias de representantes en otros países, se investiga si hay competidores con ventas reales y se propone un piloto de seis meses sin exclusividad. La comisión alta no compensa la falta de evidencia de demanda.

### Caso 2 — nivel intermedio

**Situación.** El CRM de Ruta Andina tiene oportunidades en etapa Negociación desde hace ocho meses sin movimiento, y el forecast oficial las cuenta al 60 %.

**Decisión razonada.** Se define una regla de caducidad: una oportunidad sin actividad en un periodo establecido vuelve a una etapa anterior o se cierra como perdida con motivo. Se recalcula el forecast con datos limpios y se comunica la corrección y su causa, para no parecer un cambio arbitrario.

### Caso 3 — nivel avanzado

**Situación.** Dos proveedores representados por Ruta Andina compiten por un mismo cliente que pide recomendación. Uno paga 12 % de comisión; el otro, 7 %, pero encaja mejor con la necesidad del cliente.

**Decisión razonada.** Hay conflicto de interés y se declara. Se documenta la necesidad del cliente, se compara con criterios objetivos y se recomienda el que mejor encaja, informando al cliente que ambos son representados y que las comisiones difieren. La política interna establece que la comisión no puede ser criterio de recomendación; el registro queda en el CRM.

## 🧯 Riesgos jurídicos, éticos, comerciales y reputacionales

- **Jurídico.** Un CRM con datos personales de clientes exige base de licitud, finalidad, seguridad y atención de derechos según [Ley 19.628](https://www.bcn.cl/leychile/navegar?idNorma=141599) y [Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272); las promesas de la propuesta pueden obligar según [Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438) y el régimen de mandato y comisión de [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974).
- **Ético.** Elegir al proveedor por comisión y no por beneficio para el cliente, o recomendar sin declarar un conflicto de interés, vicia la intermediación aunque ninguna norma lo prohíba.
- **Comercial.** Un forecast sobreestimado lleva a comprometer gasto, inventario o contratación con ingresos que no llegarán, y un proveedor mal elegido arrastra a toda la cartera.
- **Reputacional.** Un representante que promete más de lo que el proveedor ofrece daña a ambos, y el intermediario suele ser el primer responsable a los ojos del cliente.

## 🔬 Laboratorio

El laboratorio asociado es [CRM de intermediación comercial](labs/lab-04-crm-de-intermediacion-comercial.md). Entrega: Modelo de datos validado, tablero con pronóstico ponderado y comisión esperada, informe de calidad de datos y política de privacidad del CRM de una página.

## ✍️ Ejercicios

1. Elabora la matriz ponderada para elegir entre tres proveedores reales o ficticios de un mismo producto con cinco criterios, un veto y una prueba de sensibilidad de dos pesos.
2. Diseña las tablas del CRM de intermediación con sus campos clave y relaciones y explica por qué un cliente no debe ver las oportunidades de otro proveedor.
3. Redacta los criterios de calificación de oportunidades de un intermediario de tu elección, con la evidencia que se exige en cada uno.
4. Recalcula el forecast del ejemplo si la oportunidad 3 pasa a Negociación y la 6 se pierde. Compara con el valor anterior y explica el sesgo.
5. Elabora una propuesta de una página con alcance, supuestos, exclusiones, vigencia y la frase que delimita quién responde por qué.
6. Diseña un tablero mensual de conciliación de comisiones con tres cifras y la regla de investigación de diferencias.
7. Define diez indicadores para evaluar un canal e indica cuáles medirían calidad y cuáles volumen, y cómo evitarías que se manipulen.

## ⚠️ Errores habituales

- **Elegir al proveedor por la comisión más alta.** Aplica criterios de veto y sensibilidad, y fija los pesos antes de conocer los puntajes.
- **Calificar con intuición y sin registro.** Usa criterios escritos y deja la evidencia en el CRM.
- **Prometer en la propuesta lo que el proveedor no ha comprometido.** Declara alcance y límites, y respalda cada afirmación con un documento.
- **Usar probabilidades por etapa sin comprobarlas.** Calibra con el historial y reporta rango cuando la muestra es pequeña.
- **Mezclar en una tabla a proveedor, cliente y representado.** Modela cada entidad con su relación para proteger la confidencialidad y registrar a quién se debe lealtad.
- **No conciliar las comisiones.** Compara cada mes lo esperado, lo informado y lo cobrado, y reclama dentro del plazo contractual.
- **Evaluar canales sólo por ventas.** Incluye retención, reclamos, cumplimiento y rentabilidad.

## ✅ Evaluación

**Rúbrica.**

| Criterio | Peso | Evidencia de logro |
|---|---|---|
| Selección de proveedores | 30 % | aplica criterios ponderados, veto y sensibilidad, y justifica los pesos |
| Modelo de datos y CRM | 25 % | representa la relación triangular con comisiones y contratos sin exponer información cruzada |
| Forecast y calibración | 25 % | calcula ingenuo y calibrado, mide el sesgo y la cobertura |
| Propuesta y conducta | 20 % | limita las promesas a lo verificable y declara conflictos |

**Preguntas de comprobación.**

1. ¿Por qué un criterio de veto no debe compensarse con puntaje?
2. ¿Qué muestra la prueba de sensibilidad de una matriz ponderada y qué hace si invierte el ranking?
3. ¿Cuál es la diferencia entre cliente, representado y proveedor en el modelo de datos del CRM?
4. ¿Por qué el forecast calibrado es preferible al que usa probabilidades por regla y cuándo no basta?
5. ¿Qué debe decir una propuesta sobre quién responde por qué?
6. ¿Qué indicadores de un canal miden calidad y cuáles sólo volumen?

## 🌐 Glosario bilingüe

| Español | English | Definición |
|---|---|---|
| calificación de oportunidades | lead qualification | evaluación del ajuste, necesidad y capacidad de compra antes de invertir tiempo |
| matriz de decisión ponderada | weighted decision matrix | tabla que puntúa alternativas contra criterios con pesos explícitos |
| criterio de veto | knock-out criterion | condición mínima cuyo fallo elimina la alternativa sin compensación |
| embudo de ventas | sales pipeline | conjunto de oportunidades abiertas ordenadas por etapa |
| pronóstico ponderado | weighted forecast | monto esperado multiplicado por la probabilidad de cierre por etapa |
| calibración | calibration | ajuste de probabilidades con la tasa de cierre realmente observada |
| cobertura del embudo | pipeline coverage | valor del embudo dividido por la meta del periodo |
| operaciones de ingresos | revenue operations (RevOps) | alineación de procesos, datos y métricas entre marketing, ventas y posventa |
| diligencia debida | due diligence | verificación previa de la solidez, legalidad y reputación de una contraparte |

## 🔗 Programas hermanos

Esta clase no reproduce la teoría que pertenece a otros programas del ecosistema; la remite:

- **commerce-operating-system.** flujo de pedido a cobro, administración de catálogo y conciliación de comisiones
- **modern-business-creation-program.** validación de demanda y modelo de negocio de la representación
- **integral-legal-studies-program.** contenido de contratos de representación, exclusividad y protección de datos

## 🇨🇱 Contexto chileno

La norma manda sobre el material pedagógico. Antes de aplicar cualquier recomendación en una operación real, contrasta su texto vigente:

- [Ley 19.628](https://www.bcn.cl/leychile/navegar?idNorma=141599) — *Sobre protección de la vida privada* (Ministerio Secretaría General de la Presidencia): régimen previo de datos personales, todavía aplicable en lo no derogado.
- [Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272) — *Regula la protección y el tratamiento de los datos personales y crea la Agencia de Protección de Datos Personales* (Ministerio Secretaría General de la Presidencia): tratamiento de datos personales, bases de licitud y derechos del titular.
- [Ley 19.496](https://www.bcn.cl/leychile/navegar?idNorma=61438) — *Establece normas sobre protección de los derechos de los consumidores* (Ministerio de Economía, Fomento y Reconstrucción): derechos del consumidor, publicidad engañosa, información y garantías.
- [Código de Comercio](https://www.bcn.cl/leychile/navegar?idNorma=1974) — *Código de Comercio* (Ministerio de Justicia): mandato comercial, comisión mercantil y actos de comercio.

## 🧭 Síntesis y puente con otras clases

El intermediario gana si capta oportunidades, las califica, elige proveedores con criterio, propone con claridad y pronostica con honestidad. La clase une esas tareas en una operación sostenida por un CRM de dos lados. Se alimenta de la rentabilidad de la clase 07, que dice dónde conviene invertir tiempo, y de las fronteras de la clase 02, que dicen qué puede prometerse. Prepara las clases 09 y 11, donde el proveedor y el cliente tienen exigencias regulatorias propias. La regla central es separar la recomendación del interés económico propio: la comisión se declara, y el proveedor mejor pagado no gana por pagar mejor. Un pronóstico que se revisa cada semana con las mismas reglas vale más que uno brillante que nadie puede reproducir.

## 📗 Referencias verificables

- Aaron Ross y Marylou Tyler — [*Predictable Revenue*](https://openlibrary.org/isbn/9780984380213) (2011) · ISBN 9780984380213 — **aporta a esta clase:** el pipeline predecible derivado de una relación medida entre actividad y resultado. **Dónde buscarlo:** los capítulos sobre generación predecible. **Acceso:** comprar o biblioteca.
- Douglas W. Hubbard — [*How to Measure Anything*](https://openlibrary.org/isbn/9781118836446) (2014, 3.ª ed.) · ISBN 9781118836446 — **aporta a esta clase:** la calibración de estimaciones subjetivas como habilidad entrenable. **Dónde buscarlo:** los capítulos sobre estimación calibrada. **Acceso:** comprar o biblioteca.
- Anne T. Coughlan, Erin Anderson, Louis W. Stern y Adel I. El-Ansary — [*Marketing Channels*](https://openlibrary.org/isbn/9780130338426) (2001, 6.ª ed.) · ISBN 9780130338426 — **aporta a esta clase:** un canal de marketing es un conjunto de flujos —posesión física, propiedad, promoción, negociación, financiamiento, riesgo y pago— que se reparten entre fabricante, intermediarios y cliente. **Dónde buscarlo:** los capítulos sobre diseño de canales, flujos de servicio, poder y conflicto entre miembros del canal. **Acceso:** comprar o biblioteca.
- Robert B. Miller y Stephen E. Heiman — [*The New Strategic Selling*](https://openlibrary.org/isbn/9780446695190) (2005) · ISBN 9780446695190 — **aporta a esta clase:** los roles de compra: usuario, técnico, económico y entrenador. **Dónde buscarlo:** los capítulos sobre influencias de compra. **Acceso:** comprar o biblioteca.

> Las obras se citan, no se reproducen. Si la idea no está donde se indica, corresponde reportarlo como error del material. No se citan números de página porque cambian entre ediciones.

[⬅ Anterior](clase-07-recurrencia-reversion-gastos-y-rentabilidad-por-canal.md) · [Especialización](README.md) · [Siguiente ➡](clase-09-comercio-internacional-y-representacion-de-proveedores-extranjeros.md)
