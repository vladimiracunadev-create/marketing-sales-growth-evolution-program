# -*- coding: utf-8 -*-
"""Clases 07–09 de la especialización de intermediación comercial, representación y venta especializada.

Todos los datos de Ruta Andina SpA son sintéticos. Las obras y normas se citan, no se reproducen."""

CLASES_C = [
    dict(
        n="07", slug="recurrencia-reversion-gastos-y-rentabilidad-por-canal",
        titulo="Ingresos recurrentes, reversión de comisiones, gastos y rentabilidad por cliente y canal",
        nivel="3 · Operación", anfitriona="22.08", lab="03",
        pregunta="¿Cuánto de lo que parece ganado se queda realmente en el bolsillo del intermediario después de bajas, devoluciones, reversiones y gastos, y qué canal merece más esfuerzo?",
        tesis="Una comisión anunciada no es un ingreso: es una expectativa que se confirma cuando el cliente paga, permanece y no devuelve. El intermediario que sólo mira la venta cerrada ve un ingreso bruto; el que mira la cartera recurrente, descuenta las reversiones, imputa los gastos comerciales y calcula el margen de contribución por cliente y por canal ve un negocio. Esta clase enseña a construir ese estado de resultados, a diseñar incentivos que no premien lo que luego se revierte y a reconocer los tres patrones que lo falsean: gaming, sandbagging y churn oculto.",
        resultados=[
            "calcular el ingreso neto de una cartera recurrente aplicando comisión de alta, comisión recurrente, notas de crédito y reversión escalonada",
            "diseñar una cláusula de reversión con periodo de gracia y justificar cada tramo con la causa económica que cubre",
            "construir un estado de resultados por cliente y por canal con margen de contribución, payback y relación LTV/CAC del intermediario",
            "distinguir bonificación por objetivos de comisión y detectar cuándo un umbral induce gaming o sandbagging",
            "identificar churn oculto y cartera inflada mediante indicadores de retención, cobranza efectiva y antigüedad de la cartera",
        ],
        def_simple="Un ingreso recurrente es una comisión que se repite mientras el cliente siga pagando; una reversión es la devolución de una comisión que ya se cobró cuando el negocio que la justificó se cae.",
        def_formal="Ingreso recurrente del intermediario es la comisión periódica devengada sobre un flujo de facturación repetido de un cliente intermediado, condicionada a la vigencia del contrato subyacente y al pago efectivo del cliente. La reversión (clawback) es la obligación contractual de restituir total o parcialmente una comisión pagada cuando, dentro de una ventana definida, ocurre una baja, un impago, una devolución o una anulación del negocio que la originó. La rentabilidad por cliente o canal es el margen de contribución, es decir, el ingreso neto menos los gastos comerciales directamente atribuibles, medido contra el costo de adquirirlo y el valor que genera durante su permanencia.",
        conceptos=[
            ("ingreso recurrente", "comisión que se repite en cada periodo de facturación mientras el contrato del cliente siga vigente y pagado"),
            ("comisión de alta", "pago único, generalmente anticipado, por conseguir y activar al cliente; es la más expuesta a reversión"),
            ("comisión de renovación", "pago por la continuidad del cliente al vencer un periodo contratado; premia retención, no sólo captura"),
            ("reversión o clawback", "devolución o compensación de una comisión ya pagada cuando el negocio se cae dentro de la ventana pactada"),
            ("periodo de gracia", "ventana inicial en la que la baja no revierte la comisión, o en la que la reversión es parcial; reparte el riesgo entre las partes"),
            ("margen de contribución", "ingreso neto menos los gastos comerciales atribuibles al cliente o canal, antes de costos generales"),
            ("payback del intermediario", "meses necesarios para que las comisiones netas de un cliente cubran lo gastado en conseguirlo"),
            ("LTV/CAC del intermediario", "relación entre el ingreso neto esperado durante la vida del cliente y el costo de adquirirlo"),
            ("churn oculto", "pérdida de clientes que no aparece en el indicador reportado porque se mide de forma que la esconde"),
        ],
        fundamentos=[
            "La primera disciplina del intermediario recurrente es distinguir devengar, facturar, cobrar y consolidar. La comisión se devenga cuando el cliente consume o paga el servicio, se factura al proveedor según el calendario del contrato, se cobra cuando el proveedor liquida y se consolida cuando vence la ventana de reversión. Un estado de resultados honesto reconoce el ingreso en el punto que el contrato lo hace firme, no en el que el vendedor lo celebra. Esto parece contable, pero cambia conductas: si el equipo cobra su comisión de alta el día de la firma y la empresa la consolida a los 180 días, los dos miden cosas distintas y el desacuerdo se descubre recién cuando el proveedor descuenta una baja.",
            "El ingreso recurrente cambia la economía de la representación porque convierte una venta en una cartera. La comisión de alta paga el esfuerzo de captura; la comisión recurrente paga la permanencia y, por tanto, la calidad del cliente que se trajo. Un diseño sólo con comisión de alta atrae a quien cierra rápido sin mirar si el cliente se queda; un diseño sólo recurrente deja al intermediario sin caja durante el periodo de captura y encarece su financiamiento. La mayoría de los contratos sanos combinan ambos con una proporción coherente con el costo de captar y con el horizonte durante el cual el intermediario puede influir razonablemente en la permanencia del cliente.",
            "La comisión por renovación es una herramienta distinta de la recurrente. La recurrente se paga mes a mes mientras exista el flujo; la de renovación se paga al cruzar un umbral de decisión del cliente, como el vencimiento anual. Se justifica cuando el intermediario realiza trabajo real en ese momento: revisar el uso, renegociar condiciones, reemplazar un contacto que se fue. Si el intermediario no hace nada, pagar renovación es pagar una renta sin servicio, y el proveedor tiene razón en revisarla. Si hace el trabajo y el proveedor la elimina, el intermediario queda con la obligación de servir sin retribución. Por eso conviene escribir qué actividades se esperan en la renovación y cómo se verifican.",
            "La reversión es el mecanismo con que se reparte el riesgo de que el cliente captado no sea bueno. Sin reversión, el proveedor asume todo el riesgo de baja temprana y tenderá a pagar menos o a exigir más condiciones. Con reversión total e ilimitada, el intermediario asume un riesgo que no controla, como una quiebra del cliente o un cambio de producto del proveedor, y exigirá una comisión mayor o dejará de representar. La reversión escalonada por periodo cubre una idea intermedia: en los primeros meses la baja suele reflejar mala calificación y se revierte casi todo; después refleja decisiones del cliente o del proveedor y se revierte menos o nada. Cada tramo debe poder explicarse por su causa económica.",
            "Las causas de reversión deben listarse y separarse. Un impago del cliente, una cancelación voluntaria, una devolución por garantía, una anulación por error de facturación y una terminación por incumplimiento del proveedor son hechos distintos. No es razonable que el intermediario devuelva comisión cuando el proveedor incumplió o descontinuó el producto; tampoco que la conserve cuando entregó datos falsos del cliente. Un contrato claro define quién carga cada causa, qué evidencia la acredita y cuánto plazo tiene el proveedor para reclamarla, de modo que la liquidación no se convierta en una negociación mensual. La norma comercial aplicable al mandato y a la comisión mercantil, {n:codigo-comercio}, entrega el marco; el contrato precisa los detalles.",
            "Los gastos comerciales completan el cuadro y casi siempre se subestiman. Viajes, ferias, muestras, demostraciones, licencias de herramientas, atención de preventa, tiempo de especialistas y costo financiero de esperar los pagos son gastos que la comisión debe cubrir. Un gasto es atribuible cuando desaparecería si el cliente o el canal desaparecieran; un gasto compartido se reparte con un criterio explícito y estable, no con el que más favorece al canal que se quiere defender. El margen de contribución sirve para decidir dónde seguir invirtiendo; el resultado después de costos generales sirve para saber si el negocio completo es viable. Confundirlos produce canales que parecen rentables sólo porque se les cargó poco.",
            "La rentabilidad por cliente y canal se mide con tres números que se leen juntos. El margen de contribución dice si cada cliente deja algo después de sus gastos; el payback dice cuánto tarda en recuperarse la inversión de captura; la relación entre el valor de vida y el costo de adquisición dice cuántas veces se recupera esa inversión durante la permanencia esperada. Un canal con payback de doce meses y retención baja puede ser peor que uno con payback de tres. El valor de vida depende de la retención: si cada año se pierde el treinta por ciento de los clientes, la vida esperada es de poco más de tres años, y proyectar diez es optimismo, no cálculo.",
            "Los incentivos mal diseñados son la fuente más frecuente de ingresos que luego se revierten. El gaming ocurre cuando el vendedor optimiza la métrica y no el objetivo: cierra clientes que sabe que no pagarán, divide un contrato para cruzar un umbral o adelanta la firma al cierre del trimestre. El sandbagging consiste en retrasar cierres para caer en un periodo con tasa o umbral más favorable. El churn oculto aparece cuando se mide retención de logos y no de ingresos, o se excluyen los clientes dados de baja durante la gracia. La respuesta no es desconfiar del equipo, sino diseñar el incentivo para que lo conveniente para el vendedor sea también lo conveniente para el proveedor y para el cliente.",
            "El caso de Wells Fargo de 2016 es el ejemplo más citado de lo que ocurre cuando metas de venta agresivas se combinan con una medición que no verifica el valor para el cliente: se abrieron cuentas que los clientes no habían autorizado para cumplir objetivos. Aunque el sector, la escala y la regulación son distintos, la lección se traslada a cualquier intermediario: lo que se mide y se paga es lo que se produce. Una comisión que premia el volumen sin verificar permanencia, pago y consentimiento del cliente incentiva la conducta que después se sanciona, se revierte y daña la reputación del intermediario y de quien lo contrató. La corrección empieza por la medición: antes de discutir la ética del equipo, se revisa qué premia exactamente la fórmula y qué no verifica.",
        ],
        distinciones=[
            ("Comisión no es remuneración laboral", "la comisión mercantil retribuye un resultado de un intermediario independiente; el sueldo variable de un trabajador depende de un vínculo de subordinación que se analiza con {n:codigo-trabajo}"),
            ("Devengar no es cobrar", "devengar reconoce el derecho; cobrar es recibir el dinero; consolidar es que ya no pueda revertirse"),
            ("Reversión no es multa", "la reversión devuelve un ingreso que dejó de estar justificado; la multa sanciona un incumplimiento y requiere cláusula penal específica"),
            ("Bonificación no es comisión", "la bonificación premia un objetivo agregado en un periodo; la comisión se vincula a cada negocio"),
            ("Margen de contribución no es utilidad", "el margen resta los gastos atribuibles; la utilidad resta además los costos generales y financieros"),
            ("Retención de logos no es retención de ingresos", "perder pocos clientes pequeños no equivale a perder pocos ingresos; hay que medir ambas"),
            ("Ingreso recurrente no es ingreso garantizado", "depende de que el contrato siga vigente, de que el cliente pague y de que el proveedor liquide"),
        ],
        metodo=[
            "mapear el ciclo completo de cada comisión: devengo, facturación, cobro y consolidación, con las fechas y los responsables",
            "listar las causas de baja, impago, devolución y anulación y asignar a cada una quién carga el efecto y con qué evidencia",
            "definir la ventana de reversión por tramos con su justificación económica y su porcentaje",
            "calcular la comisión neta de cada cliente mes a mes aplicando alta, recurrente, notas de crédito y reversiones",
            "imputar los gastos comerciales atribuibles por cliente y repartir los compartidos con un criterio escrito",
            "obtener margen de contribución, payback y relación LTV/CAC por cliente y por canal, con la retención observada",
            "revisar los incentivos buscando conductas que mejoren la métrica y empeoren el negocio, y corregir el diseño",
            "documentar supuestos, fuentes de datos y fecha de corte para que el cálculo sea reproducible por un tercero",
        ],
        matriz_intro="Estas decisiones recurren en cualquier representación con ingresos repetidos. La columna de condición indica la evidencia mínima antes de actuar.",
        matriz=[
            ("El cliente cancela dentro de la primera ventana", "revertir según el tramo y registrar la causa", "la baja está acreditada y el cliente fue calificado por el intermediario", "se discute la causa y la liquidación se retrasa"),
            ("El cliente cancela por incumplimiento del proveedor", "no revertir; reclamar al proveedor la recurrencia perdida si el contrato lo prevé", "existe constancia del incumplimiento", "el intermediario financia un riesgo ajeno"),
            ("Nota de crédito por error de facturación del proveedor", "ajustar sólo el mes afectado, sin tocar la comisión de alta", "la nota enlaza con la factura original", "se revierte más de lo debido y se erosiona la confianza"),
            ("Un canal tiene payback largo y retención baja", "reducir inversión o rediseñar el canal antes de escalar", "el payback y la retención están medidos con datos propios", "se escala un canal que pierde dinero con cada cliente nuevo"),
            ("Un vendedor concentra cierres en el último día del periodo", "revisar calidad de cartera y comportamiento antes de pagar bonos", "se compara retención de esos cierres con el resto", "se institucionaliza el sandbagging y el adelanto de firmas"),
            ("El proveedor propone eliminar la comisión de renovación", "negociar a cambio de actividad verificable o ajustar la comisión de alta", "se documenta qué trabajo se hace en la renovación", "el intermediario pierde incentivo para retener sin que lo advierta"),
            ("La retención de logos es alta pero la de ingresos cae", "investigar bajas de clientes grandes y concentración de cartera", "se mide retención neta de ingresos mensual", "se reporta salud que no existe y se descubre al perder el cliente ancla"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA (datos sintéticos, cifras en miles de pesos) intermedia para un proveedor de software de gestión una cartera de ocho clientes activados el mismo mes, con facturación mensual de A 1.200, B 900, C 1.500, D 600, E 2.000, F 750, G 1.050 y H 1.000. El contrato paga una comisión de alta del 50 % del primer mes y una comisión recurrente del 8 % del valor efectivamente cobrado desde el mes 2. Revierte el 100 % de la comisión de alta si el cliente cancela dentro de los primeros 90 días, el 50 % entre los días 91 y 180 y nada después. El cliente D cancela tras facturar 2 meses; F cancela tras facturar 5 meses; a G se le emite una nota de crédito por el mes 4 completo. Calcula la comisión neta de los primeros seis meses.",
            pasos=[
                "La facturación mensual conjunta es 1.200 + 900 + 1.500 + 600 + 2.000 + 750 + 1.050 + 1.000 = 9.000. La comisión de alta es 50 % de 9.000 = 4.500.",
                "Mes 2: se cobran los ocho clientes, 9.000; comisión recurrente 8 % = 720.",
                "Mes 3: D ya canceló; se cobran 9.000 − 600 = 8.400; comisión 8 % = 672.",
                "Mes 4: además se devuelve el mes de G (nota de crédito de 1.050); se cobran 8.400 − 1.050 = 7.350; comisión 8 % = 588.",
                "Mes 5: G vuelve a pagar y F paga su último mes; se cobran 8.400; comisión 8 % = 672.",
                "Mes 6: F ya canceló; se cobran 8.400 − 750 = 7.650; comisión 8 % = 612. La recurrente acumulada es 720 + 672 + 588 + 672 + 612 = 3.264 y el bruto de los seis meses es 4.500 + 3.264 = 7.764.",
                "Reversión de D: canceló a los 60 días, dentro del primer tramo; se devuelve 100 % de su alta, que era 50 % de 600 = 300.",
                "Reversión de F: canceló a los 150 días, en el segundo tramo; se devuelve 50 % de su alta, que era 50 % de 750 = 375, es decir 187,5. La reversión total es 300 + 187,5 = 487,5.",
                "La comisión neta es 7.764 − 487,5 = 7.276,5. Una proyección ingenua, que supusiera los ocho clientes pagando los seis meses, habría dado 4.500 + 8 % × 9.000 × 5 = 8.100.",
            ],
            resultado="La comisión neta real es 7.276,5 miles, 823,5 menos que la proyección ingenua de 8.100, una sobreestimación de 10,2 %. De esa diferencia, 487,5 provienen de la reversión de las altas y 336 de los meses no cobrados por bajas y nota de crédito. Lo que se conserva sin riesgo de reversión es mayor sólo cuando vence la ventana de 180 días; antes de eso, una parte de la caja pertenece de forma condicionada al proveedor, y la empresa debe provisionarla.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina compara dos canales durante un año (datos sintéticos, miles de pesos). El canal de ferias generó 13 clientes, ingresos netos por comisión de 6.000 y gastos comerciales directos de 3.900; su retención anual observada es 70 %. El canal de referidos generó 10 clientes, ingresos netos de 4.000 y gastos de 800; su retención anual es 85 %. El contrato limita la comisión recurrente a cinco años. Calcula margen de contribución, costo de adquisición, payback y relación LTV/CAC, usando la vida esperada 1/(1 − retención) con tope de cinco años.",
            pasos=[
                "Ferias: margen de contribución = 6.000 − 3.900 = 2.100, que es 35 % del ingreso. Referidos: 4.000 − 800 = 3.200, es decir 80 %.",
                "Costo de adquisición por cliente: ferias 3.900 / 13 = 300; referidos 800 / 10 = 80.",
                "Ingreso anual por cliente: ferias 6.000 / 13 ≈ 461,5; referidos 4.000 / 10 = 400. Ingreso mensual: 38,5 y 33,3.",
                "Payback = costo de adquisición / ingreso mensual por cliente: ferias 300 / 38,5 ≈ 7,8 meses; referidos 80 / 33,3 = 2,4 meses.",
                "Vida esperada: ferias 1 / (1 − 0,70) = 3,33 años; referidos 1 / (1 − 0,85) = 6,67 años, que el tope contractual limita a 5.",
                "Valor de vida por cliente: ferias 461,5 × 3,33 ≈ 1.538; referidos 400 × 5 = 2.000.",
                "Relación LTV/CAC: ferias 1.538 / 300 ≈ 5,1; referidos 2.000 / 80 = 25.",
            ],
            resultado="Ambos canales son rentables en margen de contribución, pero el de referidos recupera su inversión en 2,4 meses frente a 7,8 y entrega 25 veces su costo frente a 5,1. La conclusión no es cerrar ferias, que sirven para captar clientes que no llegan por referido, sino fijar un tope de gasto por cliente, medir retención por cohorte y mejorar el servicio posventa hasta acercar la retención del canal al 80 %. Con ese cambio la vida esperada pasaría a 5 años y la relación a unas 7,7 veces, sin gastar más en captar.",
        ),
        codigo=dict(
            titulo="Comisión neta con reversión escalonada y P&L por canal",
            lenguaje="python",
            fuente='''ALTA, REC = 0.50, 0.08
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
print("referidos", canal(4000, 800, 10, 0.85))''',
            explicacion="El primer bloque reproduce el ejemplo resuelto: separa lo cobrado de lo facturado, aplica los tramos de reversión sobre la comisión de alta y entrega 7.276,5. El segundo calcula contribución, costo de adquisición, payback y LTV/CAC por canal. Cambiar los parámetros, por ejemplo la retención de ferias, permite ver cómo se mueve la rentabilidad. El código no usa dependencias y su resultado debe coincidir con los cálculos a mano; si no coincide, el error está en alguno de los dos.",
        ),
        glosario=[
            ("comisión de alta", "activation commission", "pago único por conseguir y activar un cliente, expuesto a reversión temprana"),
            ("ingreso recurrente mensual", "monthly recurring revenue (MRR)", "facturación repetida mensual atribuible a los clientes vigentes"),
            ("reversión de comisión", "commission clawback", "devolución de una comisión pagada cuando el negocio se cae dentro de la ventana pactada"),
            ("periodo de gracia", "grace period", "ventana inicial con reversión nula o parcial que reparte el riesgo entre las partes"),
            ("margen de contribución", "contribution margin", "ingreso neto menos gastos comerciales atribuibles"),
            ("costo de adquisición de cliente", "customer acquisition cost (CAC)", "gasto total de captar un cliente dividido por clientes captados"),
            ("valor de vida del cliente", "customer lifetime value (LTV)", "ingreso neto esperado durante la permanencia del cliente"),
            ("retención neta de ingresos", "net revenue retention", "ingresos de una cohorte hoy sobre sus ingresos iniciales, incluyendo bajas y expansión"),
            ("sandbagging", "sandbagging", "retraso deliberado de cierres para caer en un periodo con umbral o tasa más favorable"),
        ],
        programas_hermanos=[
            ("finance-and-banking-evolution-program", "valor del dinero en el tiempo, descuento de flujos y matemática financiera de los pagos diferidos"),
            ("integral-legal-studies-program", "naturaleza jurídica de la comisión, cláusulas penales y de reversión y su exigibilidad"),
            ("commerce-operating-system", "operación de pedidos, liquidación y conciliación entre proveedor, intermediario y cliente"),
        ],
        casos=[
            ("básico", "Un agente cobra la comisión de alta de once clientes en marzo y celebra su mejor trimestre. En junio, tres de ellos dejan de pagar y el proveedor descuenta la comisión de la liquidación.", "El agente trató como consolidado un ingreso que estaba en periodo de reversión. Se corrige separando en su estado de resultados lo devengado de lo consolidado y provisionando la reversión esperada con la tasa histórica de baja temprana. Se acuerda con el proveedor un calendario de liquidación por escrito."),
            ("intermedio", "Un vendedor de Ruta Andina cierra dos contratos grandes el último día del trimestre y, cuando el nuevo trimestre trae una tasa de comisión mayor, aplaza sistemáticamente los cierres del último mes del periodo anterior.", "Es sandbagging, no habilidad comercial. Se compara la distribución de cierres por día del periodo y la retención de esos clientes, y se rediseña el incentivo con un único tramo por cohorte de seis meses y bonificación sobre retención. No se acusa a nadie sin datos: se mide primero el patrón."),
            ("avanzado", "El proveedor propone suprimir la comisión de renovación y compensar subiendo la comisión de alta en cinco puntos. Ruta Andina observa que gran parte de su trabajo es precisamente renovar, y su canal de referidos tiene retención de 85 %.", "Se evalúa con el modelo de cartera: se compara el ingreso esperado a cinco años en ambos esquemas con las retenciones medidas. Se acepta si el nuevo esquema da un ingreso equivalente con un riesgo de reversión conocido; si no, se contrapropone una renovación por actividad verificable. La decisión se documenta con los supuestos y su fecha de revisión."),
        ],
        riesgos=[
            ("Jurídico", "Una cláusula de reversión ilimitada o sin causa precisa puede ser cuestionada por abusiva o por desequilibrio entre las partes, y la calificación de la relación como laboral cambia las obligaciones del proveedor ({n:codigo-trabajo}); el marco comercial es {n:codigo-comercio}. Si el cliente final es consumidor, la devolución y el retracto se rigen por {n:ley-19496}."),
            ("Ético", "Diseñar un incentivo que se sabe que empuja a cerrar clientes que no pagarán, o ocultar al cliente que la devolución afecta la comisión del vendedor, traslada el riesgo a quien no puede evaluarlo."),
            ("Comercial", "Escalar un canal sin medir retención y payback financia pérdidas con la caja de la comisión de alta y deja un pasivo de reversión que aparece meses después."),
            ("Reputacional", "Una liquidación que se corrige mes a mes por disputas de reversión desgasta la relación con el proveedor y con el equipo, y una práctica de cierres de baja calidad daña la marca de ambos."),
            ("Financiero", "Consumir como caja libre una comisión sujeta a reversión deja a la empresa sin liquidez cuando el proveedor compensa contra pagos futuros."),
        ],
        ejercicios=[
            "Rehace el ejemplo resuelto cambiando el periodo de gracia a 120 días con reversión de 100 % y de ahí a 240 con 50 %. Indica cómo cambia la reversión de D y de F y cuál es la comisión neta.",
            "Modifica el ejemplo para que G cancele tras el mes 4 en lugar de recibir una nota de crédito. Calcula la reversión y compara con el caso original.",
            "Con los datos de la cartera, calcula la retención de logos y la retención de ingresos al mes 6. Explica por qué difieren y cuál de las dos oculta más.",
            "Calcula payback y LTV/CAC del canal de ferias si el gasto baja a 3.000 y la retención sube a 78 %. Indica cuál de los dos cambios aporta más y por qué.",
            "Diseña un esquema de bonificación trimestral que premie retención a seis meses en lugar de volumen de cierres y enumera tres formas en que podría manipularse.",
            "Escribe una cláusula de reversión con tres tramos, tres causas excluidas y el plazo del proveedor para reclamar, y señala qué parte conviene contrastar con asesoría jurídica.",
            "Ejecuta el código del laboratorio, cambia dos parámetros y explica en un párrafo qué decisión comercial cambiaría con el nuevo resultado.",
        ],
        errores=[
            ("Reconocer como ingreso la comisión de alta el día de la firma", "Separa devengado, cobrado y consolidado, y provisiona la reversión esperada."),
            ("Proyectar la cartera sin bajas ni devoluciones", "Aplica la retención observada por cohorte, no la meta comercial."),
            ("Medir sólo retención de logos", "Mide también retención neta de ingresos para ver pérdidas en clientes grandes."),
            ("Repartir gastos compartidos con el criterio que mejor trata al canal favorito", "Fija un criterio escrito y estable y revísalo una vez al año."),
            ("Calcular LTV con una vida de diez años sin sustento", "Usa 1/(1 − retención) con tope contractual y revisa con datos reales."),
            ("Pagar bonificación por volumen sin verificar pago y permanencia", "Condiciona el bono a clientes vigentes y cobrados a los 90 o 180 días."),
            ("Ignorar los gastos de preventa y el costo de esperar el pago", "Incluye tiempo de especialistas y costo financiero en el margen de contribución."),
        ],
        rubrica=[
            ("Cálculo de la comisión neta", "30 %", "aplica alta, recurrente, nota de crédito y reversión por tramos con cifras verificables a mano"),
            ("Rentabilidad por cliente y canal", "30 %", "obtiene contribución, CAC, payback y LTV/CAC y los interpreta con la retención"),
            ("Diseño de incentivos y reversión", "25 %", "justifica cada tramo y detecta gaming, sandbagging y churn oculto"),
            ("Reproducibilidad y límites", "15 %", "documenta supuestos, fuentes, fecha de corte y límites de los datos"),
        ],
        preguntas=[
            "¿Qué diferencia hay entre devengar, cobrar y consolidar una comisión y por qué importa para el estado de resultados del intermediario?",
            "¿Qué causa económica justifica reversión total en los primeros 90 días y parcial después?",
            "¿Por qué el margen de contribución es mejor guía de inversión que la utilidad después de costos generales?",
            "¿Qué muestra la relación LTV/CAC que no muestra el margen de contribución?",
            "¿Cómo se distingue un buen cierre de fin de periodo de un caso de sandbagging, con qué datos?",
            "¿Qué lección del caso de 2016 se aplica a un intermediario pequeño y cuál no?",
        ],
        normas=["codigo-comercio", "ley-19496", "codigo-trabajo"],
        refs=[("zoltners", "incentivos"), ("jensen-meckling", "costos-de-agencia"), ("cfpb-wells-2016", "incentivos-y-cuentas-no-autorizadas"), ("mehta", "salud")],
    ),
    dict(
        n="08", slug="captacion-seleccion-de-proveedores-propuestas-y-crm",
        titulo="Captación, calificación, selección de proveedores, propuestas, CRM y forecast del intermediario",
        nivel="3 · Operación", anfitriona="16.07", lab="04",
        pregunta="¿Cómo organiza un intermediario su trabajo diario para elegir bien qué representa, a quién atiende, qué propone y cuánto puede esperar vender?",
        tesis="El intermediario trabaja entre dos conjuntos de intereses, el de los proveedores que representa y el de los clientes que atiende, y su oficio es hacer que ambos se encuentren sin traicionar a ninguno. Eso exige operación: criterios explícitos para elegir qué representar, un embudo con etapas definidas, propuestas que describan con exactitud lo que el proveedor puede cumplir, un CRM que registre quién representa a quién y cuánta comisión está en juego, y un pronóstico calibrado con historia real. Esta clase entrega ese sistema como un conjunto de decisiones y datos, no como una lista de herramientas.",
        resultados=[
            "calificar oportunidades con criterios explícitos y descartar con justificación las que no convienen al intermediario ni al cliente",
            "construir una matriz ponderada de selección de proveedores con criterios de veto y probar su sensibilidad a los pesos",
            "diseñar el modelo de datos de un CRM de intermediación con proveedor, representado, cliente, oportunidad y comisión",
            "calcular un forecast ponderado y calibrado por etapa y compararlo con el ingenuo para medir el sesgo",
            "evaluar el desempeño de representantes y canales con indicadores que no premien conductas contrarias al cliente",
        ],
        def_simple="La operación del intermediario es el conjunto de reglas y registros con que decide qué representar, a quién atender y qué prometer, y con que sabe cuánto ha ganado y cuánto espera ganar.",
        def_formal="La operación comercial de intermediación es el sistema de procesos, criterios de decisión y registros de datos mediante el cual un intermediario capta y califica oportunidades, selecciona y gestiona las representaciones que acepta, elabora propuestas ajustadas a las capacidades verificables del proveedor, administra los contratos y comisiones asociados, y pronostica ingresos con probabilidades calibradas por etapa, bajo restricciones contractuales, de protección de datos y de conducta frente al cliente.",
        conceptos=[
            ("calificación de oportunidades", "evaluación sistemática de necesidad, capacidad de compra, urgencia, decisor y ajuste con el proveedor antes de dedicar tiempo"),
            ("matriz ponderada de decisión", "tabla que puntúa alternativas contra criterios con pesos y reglas de veto, y permite probar la sensibilidad"),
            ("criterio de veto", "condición mínima, como cumplimiento regulatorio, cuyo fallo elimina una alternativa sin importar su puntaje"),
            ("propuesta", "documento que describe qué se ofrece, a quién, bajo qué condiciones y con qué límites, ajustado a lo que el proveedor puede cumplir"),
            ("modelo de datos del CRM", "estructura de entidades y relaciones que registra proveedor, representado, cliente, oportunidad y comisión"),
            ("forecast ponderado", "suma de los montos esperados multiplicados por la probabilidad de cierre por etapa"),
            ("calibración", "ajuste de las probabilidades por etapa con la tasa de cierre histórica realmente observada"),
            ("cobertura de pipeline", "relación entre el valor total del embudo y la meta del periodo"),
            ("evaluación de canales", "comparación periódica de canales por rentabilidad, calidad de cartera, cumplimiento y riesgo"),
        ],
        fundamentos=[
            "Un intermediario no vende todo a todos. Su primera decisión operativa es qué representa, porque cada representación consume atención, reputación y, a menudo, exclusividad. Aceptar un proveedor equivale a prestarle la credibilidad que el intermediario ha construido con sus clientes, y por eso la selección no es una formalidad comercial sino una decisión de riesgo. Se evalúan la calidad del producto, la solidez del proveedor, las condiciones contractuales, la demanda real en el mercado local, el soporte posventa y el cumplimiento regulatorio. Las ofertas de representación más tentadoras suelen ser las que prometen alta comisión sobre productos con poca demanda o con riesgos que el intermediario no podrá gestionar. Por eso la selección se documenta y se revisa cuando cambian las condiciones del proveedor o del mercado.",
            "La matriz ponderada de decisión ordena el juicio sin reemplazarlo. Cada criterio recibe un peso que refleja su importancia para el negocio; cada alternativa recibe un puntaje por criterio con una escala y una evidencia declaradas; el resultado es una suma ponderada. Su valor no es el número sino la discusión que fuerza: obliga a decir qué importa más y por qué. Su debilidad es que los pesos son decisiones, y un peso mal puesto cambia el ganador. Por eso se prueba la sensibilidad, moviendo los pesos en rangos razonables, y se incorporan criterios de veto que nunca se compensan con puntaje, como la existencia de sanciones o de incumplimientos regulatorios.",
            "La calificación de oportunidades protege el recurso más escaso del intermediario, que es el tiempo. Calificar no es descartar sin criterio, sino preguntar en orden lo que determina si hay negocio: si existe una necesidad que el producto resuelve, si quien conversa puede decidir o influir, si hay presupuesto o acceso a él, si el momento es razonable y si el ajuste con el proveedor es real. Las metodologías de venta consultiva, como SPIN y los marcos de calificación de cuentas, comparten una disciplina: separar las preguntas de situación de las de problema, implicancia y necesidad, y no proponer antes de entender. La calificación honesta incluye decir al cliente que el producto no le conviene.",
            "La investigación de mercado del intermediario es más acotada que la de una empresa grande, pero igual de necesaria. Responde cuatro preguntas: quién compra y por qué, quién compite y con qué condiciones, qué precio soporta el mercado y qué barreras de entrada existen, sean regulatorias, de certificación o de relaciones. Las fuentes combinan lo público, como estadísticas oficiales y registros, con lo conversacional, como entrevistas a clientes y distribuidores. Una investigación de tres semanas con diez entrevistas bien preguntadas suele ahorrar un año de representar un producto sin demanda. El resultado se resume en una página de supuestos que luego se contrasta con las ventas reales. La disciplina consiste en escribir primero las preguntas que se quiere responder y descartar los datos que no las responden.",
            "La propuesta es el punto donde el intermediario más fácilmente compromete a otro. Describe lo que el proveedor puede cumplir, no lo que el intermediario desearía que cumpliera. Por eso incluye alcance, plazos, condiciones comerciales, supuestos, exclusiones y vigencia, y dice con claridad quién responde por qué: el proveedor por la entrega y garantías, el intermediario por la información que da y la gestión que realiza. Cualquier declaración sobre desempeño debe poder verificarse con documentos del proveedor. Un intermediario que promete plazos que no controla se convierte en fiador sin haberlo acordado, y la ley de consumo o las reglas de la competencia pueden tratar esa promesa como oferta obligatoria.",
            "El modelo de datos de un CRM de intermediación difiere del de una empresa que vende un producto propio, porque hay una relación triangular. Existen proveedores, que otorgan la representación con territorio, exclusividad, vigencia y comisión; clientes, que son los compradores o usuarios; representados, que a veces son personas distintas del cliente, como en la venta B2B2C; oportunidades, que ligan un cliente con un producto de un proveedor a través de una etapa; y comisiones, que se devengan por oportunidad y evolucionan por reversión. Cada entidad tiene su propia historia: un cliente puede abrir oportunidades con varios proveedores sin que ninguno vea las de los otros, y esa restricción debe estar en el diseño, no sólo en la política.",
            "La administración de contratos y el seguimiento de comisiones forman la parte menos visible y más financiera del trabajo. Cada contrato de representación tiene fechas de inicio y término, territorio, exclusividad, tasa, base de cálculo, calendario de liquidación y causales de reversión. Un CRM que no registra esos campos obliga a recordarlos, y la memoria es el peor sistema de control. El seguimiento de comisiones compara tres cifras que deben conciliar: lo que el intermediario espera por sus registros, lo que el proveedor informa en su liquidación y lo que efectivamente ingresa a la cuenta. Las diferencias se investigan mensualmente, mientras todavía existen los documentos de respaldo y los plazos de reclamo del contrato.",
            "El forecast ponderado transforma el embudo en una expectativa numérica, pero sólo es útil si las probabilidades por etapa son calibradas. Si la regla de la empresa dice que una etapa tiene 60 % de cierre y el historial muestra que sólo cierra el 48 %, el pronóstico sobreestima por más de una cuarta parte. La calibración exige historia: el seguimiento de cada oportunidad por etapa y su resultado final. Cuando la muestra es pequeña, la prudencia recomienda declarar intervalos y no un punto, y complementar con la cobertura de pipeline, que compara el valor total del embudo con la meta. Una cobertura menor a lo que la historia exige es una alerta temprana más útil que cualquier promedio.",
            "La gestión de representantes y la evaluación de canales cierran el ciclo. Cuando el intermediario crece, delega en subagentes, vendedores o socios, y el control cambia de naturaleza: debe verificar que el representante cumpla el código de conducta, use la información autorizada y no prometa lo que el proveedor no ofreció. Los indicadores de desempeño deben incluir calidad además de volumen: retención de los clientes captados, reclamos, devoluciones, cumplimiento de la documentación. Un canal que vende mucho y genera reclamos destruye valor, aunque su cifra de ventas sea alta. Revenue Operations aporta la mirada integral: unificar definiciones de etapas, fuentes de datos y métricas entre marketing, ventas y posventa para que todos hablen del mismo embudo.",
        ],
        distinciones=[
            ("Calificar no es descartar", "calificar es ordenar el tiempo según el ajuste; descartar es la consecuencia de una evidencia, no un prejuicio"),
            ("Propuesta no es cotización", "la cotización fija precio y condiciones; la propuesta incluye diagnóstico, alcance, supuestos y límites"),
            ("Cliente no es representado", "el cliente compra; el representado es quien otorga el mandato o la representación, lo que cambia a quién se debe lealtad en cada decisión"),
            ("Forecast no es meta", "la meta es lo que se quiere lograr; el forecast es lo que los datos hacen esperar"),
            ("Pipeline no es ingreso", "el embudo contiene probabilidades; sólo la comisión cobrada y consolidada es ingreso"),
            ("Evaluar un canal no es sólo medir ventas", "incluye retención, reclamos, cumplimiento y rentabilidad"),
        ],
        metodo=[
            "definir el perfil de cliente ideal y los criterios de calificación con evidencia exigida para cada uno",
            "investigar el mercado con fuentes públicas y entrevistas, y resumir los supuestos en una página revisable",
            "evaluar proveedores con una matriz ponderada que incluya criterios de veto y prueba de sensibilidad",
            "registrar en el CRM proveedores, clientes, oportunidades, contratos y comisiones con sus relaciones",
            "elaborar la propuesta con alcance, supuestos, exclusiones y vigencia, verificando cada afirmación con documentos del proveedor",
            "gestionar el contrato y conciliar mensualmente la comisión esperada, la informada y la recibida",
            "calcular el forecast ponderado, calibrarlo con la tasa de cierre histórica y medir la cobertura del pipeline",
            "evaluar representantes y canales con indicadores de calidad y de volumen y decidir su continuidad",
        ],
        matriz_intro="La operación se decide en puntos de bifurcación recurrentes. Esta matriz resume los más frecuentes y la evidencia que los sostiene.",
        matriz=[
            ("Un proveedor ofrece alta comisión pero baja evidencia de demanda", "no representar o hacerlo con piloto acotado", "se completó la investigación de mercado y la matriz", "se pierde reputación con un producto que no se vende"),
            ("Un proveedor falla un criterio de veto regulatorio", "descartar aunque su puntaje sea el más alto", "el criterio de veto está definido antes de evaluar", "se absorbe el riesgo de un incumplimiento ajeno"),
            ("Un cliente califica pero el producto no resuelve su problema", "recomendar no comprar y dejar la puerta abierta", "se diagnosticó necesidad con preguntas", "una venta forzada genera reclamo y reversión"),
            ("El forecast oficial supera lo que sugiere el historial", "recalibrar probabilidades y reportar rango", "hay al menos un año de oportunidades con etapa y resultado", "se toman decisiones de gasto con ingresos que no llegan"),
            ("La comisión informada por el proveedor no coincide con la esperada", "reclamar con documentos dentro del plazo", "el CRM guarda base de cálculo y fecha", "el plazo de reclamo vence y se pierde el derecho"),
            ("Un representante vende mucho pero acumula reclamos", "pausar, auditar y corregir antes de pagar bonos", "se miden reclamos por cliente captado", "se premia una conducta que daña al proveedor y al cliente"),
            ("Dos proveedores representados compiten por el mismo cliente", "informar el conflicto y recomendar con criterio documentado", "hay política de conflicto y registro de la recomendación", "se pierde la confianza del cliente y de ambos proveedores"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA debe elegir entre tres proveedores sintéticos para representar equipos de embalaje en Chile: A, B y C. Los criterios y pesos son: comisión neta esperada 25 %, calidad y soporte 25 %, cumplimiento y reputación 20 %, condiciones contractuales 15 % y demanda en el mercado 15 %, con una escala de 1 a 5 y un veto si cumplimiento y reputación es menor que 3. Puntajes: A = 4, 3, 5, 3, 4; B = 5, 2, 3, 4, 5; C = 3, 5, 4, 2, 3. Calcula la puntuación ponderada, aplica el veto y prueba qué pasa si el peso de la comisión sube a 35 % y el de calidad baja a 15 %.",
            pasos=[
                "Se verifica que los pesos suman 100 %: 25 + 25 + 20 + 15 + 15 = 100.",
                "A: 4 × 0,25 = 1,00; 3 × 0,25 = 0,75; 5 × 0,20 = 1,00; 3 × 0,15 = 0,45; 4 × 0,15 = 0,60. Total 3,80.",
                "B: 5 × 0,25 = 1,25; 2 × 0,25 = 0,50; 3 × 0,20 = 0,60; 4 × 0,15 = 0,60; 5 × 0,15 = 0,75. Total 3,70.",
                "C: 3 × 0,25 = 0,75; 5 × 0,25 = 1,25; 4 × 0,20 = 0,80; 2 × 0,15 = 0,30; 3 × 0,15 = 0,45. Total 3,55.",
                "El veto exige cumplimiento y reputación de al menos 3. Los tres lo superan; B lo hace en el límite exacto, lo que se anota como alerta para una diligencia adicional.",
                "Sensibilidad con comisión 35 % y calidad 15 %: A = 1,40 + 0,45 + 1,00 + 0,45 + 0,60 = 3,90; B = 1,75 + 0,30 + 0,60 + 0,60 + 0,75 = 4,00; C = 1,05 + 0,75 + 0,80 + 0,30 + 0,45 = 3,35.",
                "El ordenamiento cambia: con los pesos originales gana A; con más peso en la comisión gana B, que es el proveedor con peor calidad y cumplimiento justo en el umbral.",
            ],
            resultado="Con los pesos originales conviene representar a A (3,80 contra 3,70 y 3,55). Pero la diferencia entre A y B es de sólo 0,10, y bastó subir diez puntos el peso de la comisión para invertir el resultado. La conclusión operativa es doble: no se decide con una diferencia menor que la que producen los pesos razonables, y el peso de la comisión debe fijarse antes de ver los puntajes para que el interés del intermediario no elija al proveedor que más le conviene a costa del cliente. Se realiza diligencia adicional sobre A y B antes de firmar.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina tiene seis oportunidades abiertas (montos de comisión esperada en miles de pesos, datos sintéticos): 1 en etapa Calificada por 12.000; 2 en Propuesta por 8.000; 3 en Propuesta por 20.000; 4 en Negociación por 15.000; 5 en Negociación por 6.000; 6 en Cierre verbal por 10.000. La regla vigente asigna 10 %, 30 %, 60 % y 90 % de probabilidad por etapa. El historial de un año muestra que cierran realmente 7 %, 22 %, 48 % y 85 %. La meta del periodo es 40.000. Calcula forecast ingenuo, forecast calibrado, sesgo y cobertura.",
            pasos=[
                "Valor total del embudo: 12.000 + 8.000 + 20.000 + 15.000 + 6.000 + 10.000 = 71.000. Cobertura = 71.000 / 40.000 = 1,78 veces.",
                "Forecast con probabilidades de la regla: 12.000 × 0,10 = 1.200; 8.000 × 0,30 = 2.400; 20.000 × 0,30 = 6.000; 15.000 × 0,60 = 9.000; 6.000 × 0,60 = 3.600; 10.000 × 0,90 = 9.000. Suma 31.200.",
                "Forecast calibrado con el historial: 12.000 × 0,07 = 840; 8.000 × 0,22 = 1.760; 20.000 × 0,22 = 4.400; 15.000 × 0,48 = 7.200; 6.000 × 0,48 = 2.880; 10.000 × 0,85 = 8.500. Suma 25.580.",
                "Sesgo de sobreestimación: 31.200 − 25.580 = 5.620, que equivale a 22,0 % del forecast calibrado.",
                "Brecha contra la meta: 40.000 − 25.580 = 14.420. Con un cierre de 25.580, la meta se cumple sólo al 64 %.",
                "Concentración: la oportunidad 3 pesa 20.000 de 71.000 (28 %). Si no cierra, el forecast calibrado baja 4.400.",
            ],
            resultado="El pronóstico por regla de la empresa (31.200) sobreestima en 22 % lo que dice el historial (25.580), y ambos están por debajo de la meta de 40.000. La decisión no es cambiar la regla para que cuadre sino generar más oportunidades calificadas, porque con la tasa de cierre real una cobertura de 1,78 veces no alcanza para cubrir la meta. Se fija una cobertura objetivo con la fórmula meta ÷ tasa media de cierre ponderada, y se vigila la concentración en una oportunidad.",
        ),
        codigo=dict(
            titulo="Forecast ponderado calibrado y cobertura de pipeline",
            lenguaje="python",
            fuente='''etapas = ["Calificada", "Propuesta", "Negociación", "Cierre verbal"]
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
print("mayor aporte", mayor[0], round(mayor[2] * historial[mayor[1]]))''',
            explicacion="El código calcula el forecast con la regla y con las tasas calibradas, el sesgo relativo, el cumplimiento de la meta y el embudo que haría falta si se mantiene la tasa media actual. Es deliberadamente corto: el valor está en separar las probabilidades supuestas de las observadas. Al reemplazar el historial por el del propio negocio y alimentar las oportunidades desde el CRM, el mismo cálculo se convierte en el tablero semanal de pronóstico.",
        ),
        glosario=[
            ("calificación de oportunidades", "lead qualification", "evaluación del ajuste, necesidad y capacidad de compra antes de invertir tiempo"),
            ("matriz de decisión ponderada", "weighted decision matrix", "tabla que puntúa alternativas contra criterios con pesos explícitos"),
            ("criterio de veto", "knock-out criterion", "condición mínima cuyo fallo elimina la alternativa sin compensación"),
            ("embudo de ventas", "sales pipeline", "conjunto de oportunidades abiertas ordenadas por etapa"),
            ("pronóstico ponderado", "weighted forecast", "monto esperado multiplicado por la probabilidad de cierre por etapa"),
            ("calibración", "calibration", "ajuste de probabilidades con la tasa de cierre realmente observada"),
            ("cobertura del embudo", "pipeline coverage", "valor del embudo dividido por la meta del periodo"),
            ("operaciones de ingresos", "revenue operations (RevOps)", "alineación de procesos, datos y métricas entre marketing, ventas y posventa"),
            ("diligencia debida", "due diligence", "verificación previa de la solidez, legalidad y reputación de una contraparte"),
        ],
        programas_hermanos=[
            ("commerce-operating-system", "flujo de pedido a cobro, administración de catálogo y conciliación de comisiones"),
            ("modern-business-creation-program", "validación de demanda y modelo de negocio de la representación"),
            ("integral-legal-studies-program", "contenido de contratos de representación, exclusividad y protección de datos"),
        ],
        casos=[
            ("básico", "Un empresario llega con un contrato de representación de un fabricante extranjero que ofrece 15 % de comisión y exclusividad de todo el país. No hay datos de demanda ni referencias de otros representantes.", "No se firma todavía. Se aplica la matriz con veto, se piden referencias de representantes en otros países, se investiga si hay competidores con ventas reales y se propone un piloto de seis meses sin exclusividad. La comisión alta no compensa la falta de evidencia de demanda."),
            ("intermedio", "El CRM de Ruta Andina tiene oportunidades en etapa Negociación desde hace ocho meses sin movimiento, y el forecast oficial las cuenta al 60 %.", "Se define una regla de caducidad: una oportunidad sin actividad en un periodo establecido vuelve a una etapa anterior o se cierra como perdida con motivo. Se recalcula el forecast con datos limpios y se comunica la corrección y su causa, para no parecer un cambio arbitrario."),
            ("avanzado", "Dos proveedores representados por Ruta Andina compiten por un mismo cliente que pide recomendación. Uno paga 12 % de comisión; el otro, 7 %, pero encaja mejor con la necesidad del cliente.", "Hay conflicto de interés y se declara. Se documenta la necesidad del cliente, se compara con criterios objetivos y se recomienda el que mejor encaja, informando al cliente que ambos son representados y que las comisiones difieren. La política interna establece que la comisión no puede ser criterio de recomendación; el registro queda en el CRM."),
        ],
        riesgos=[
            ("Jurídico", "Un CRM con datos personales de clientes exige base de licitud, finalidad, seguridad y atención de derechos según {n:ley-19628} y {n:ley-21719}; las promesas de la propuesta pueden obligar según {n:ley-19496} y el régimen de mandato y comisión de {n:codigo-comercio}."),
            ("Ético", "Elegir al proveedor por comisión y no por beneficio para el cliente, o recomendar sin declarar un conflicto de interés, vicia la intermediación aunque ninguna norma lo prohíba."),
            ("Comercial", "Un forecast sobreestimado lleva a comprometer gasto, inventario o contratación con ingresos que no llegarán, y un proveedor mal elegido arrastra a toda la cartera."),
            ("Reputacional", "Un representante que promete más de lo que el proveedor ofrece daña a ambos, y el intermediario suele ser el primer responsable a los ojos del cliente."),
        ],
        ejercicios=[
            "Elabora la matriz ponderada para elegir entre tres proveedores reales o ficticios de un mismo producto con cinco criterios, un veto y una prueba de sensibilidad de dos pesos.",
            "Diseña las tablas del CRM de intermediación con sus campos clave y relaciones y explica por qué un cliente no debe ver las oportunidades de otro proveedor.",
            "Redacta los criterios de calificación de oportunidades de un intermediario de tu elección, con la evidencia que se exige en cada uno.",
            "Recalcula el forecast del ejemplo si la oportunidad 3 pasa a Negociación y la 6 se pierde. Compara con el valor anterior y explica el sesgo.",
            "Elabora una propuesta de una página con alcance, supuestos, exclusiones, vigencia y la frase que delimita quién responde por qué.",
            "Diseña un tablero mensual de conciliación de comisiones con tres cifras y la regla de investigación de diferencias.",
            "Define diez indicadores para evaluar un canal e indica cuáles medirían calidad y cuáles volumen, y cómo evitarías que se manipulen.",
        ],
        errores=[
            ("Elegir al proveedor por la comisión más alta", "Aplica criterios de veto y sensibilidad, y fija los pesos antes de conocer los puntajes."),
            ("Calificar con intuición y sin registro", "Usa criterios escritos y deja la evidencia en el CRM."),
            ("Prometer en la propuesta lo que el proveedor no ha comprometido", "Declara alcance y límites, y respalda cada afirmación con un documento."),
            ("Usar probabilidades por etapa sin comprobarlas", "Calibra con el historial y reporta rango cuando la muestra es pequeña."),
            ("Mezclar en una tabla a proveedor, cliente y representado", "Modela cada entidad con su relación para proteger la confidencialidad y registrar a quién se debe lealtad."),
            ("No conciliar las comisiones", "Compara cada mes lo esperado, lo informado y lo cobrado, y reclama dentro del plazo contractual."),
            ("Evaluar canales sólo por ventas", "Incluye retención, reclamos, cumplimiento y rentabilidad."),
        ],
        rubrica=[
            ("Selección de proveedores", "30 %", "aplica criterios ponderados, veto y sensibilidad, y justifica los pesos"),
            ("Modelo de datos y CRM", "25 %", "representa la relación triangular con comisiones y contratos sin exponer información cruzada"),
            ("Forecast y calibración", "25 %", "calcula ingenuo y calibrado, mide el sesgo y la cobertura"),
            ("Propuesta y conducta", "20 %", "limita las promesas a lo verificable y declara conflictos"),
        ],
        preguntas=[
            "¿Por qué un criterio de veto no debe compensarse con puntaje?",
            "¿Qué muestra la prueba de sensibilidad de una matriz ponderada y qué hace si invierte el ranking?",
            "¿Cuál es la diferencia entre cliente, representado y proveedor en el modelo de datos del CRM?",
            "¿Por qué el forecast calibrado es preferible al que usa probabilidades por regla y cuándo no basta?",
            "¿Qué debe decir una propuesta sobre quién responde por qué?",
            "¿Qué indicadores de un canal miden calidad y cuáles sólo volumen?",
        ],
        normas=["ley-19628", "ley-21719", "ley-19496", "codigo-comercio"],
        refs=[("ross", "pipeline-predecible"), ("hubbard", "calibracion"), ("coughlan-channels", "flujos-de-canal"), ("miller-heiman", "roles-compra")],
    ),
    dict(
        n="09", slug="comercio-internacional-y-representacion-de-proveedores-extranjeros",
        titulo="Comercio internacional y representación de proveedores extranjeros",
        nivel="4 · Sectores y regulación", anfitriona="22.12", lab="08",
        pregunta="¿Qué cambia cuando el proveedor, el comprador y el dinero están en países distintos, y cómo se representa a un fabricante extranjero sin asumir riesgos que no se entienden?",
        tesis="Representar a un proveedor extranjero no es vender lo mismo en otro idioma: cambian el derecho aplicable, el reparto de riesgos del transporte, el modo de cobrar, los costos que se agregan hasta que la mercadería está lista para venderse y las reglas de cumplimiento sobre sanciones y corrupción. El intermediario internacional competente domina cinco instrumentos: la elección entre agente y distribuidor, los Incoterms 2020 para repartir riesgos y costos, la convención de compraventa internacional para saber qué ley rige la venta, el riesgo de pago con sus instrumentos y el cálculo del costo puesto en destino. Con ellos puede proponer un negocio que el cliente local entienda y el proveedor pueda ejecutar.",
        resultados=[
            "distinguir agente, distribuidor y comisionista en el comercio internacional y elegir la figura según control, riesgo e inversión",
            "asignar riesgos y costos con los Incoterms 2020 e identificar lo que estas reglas no regulan",
            "determinar si la convención de compraventa internacional aplica a un contrato y cómo se excluye o complementa",
            "calcular el costo puesto en destino de una importación y comparar una oferta FOB contra una DDP",
            "comparar instrumentos de pago por costo esperado y por riesgo y diseñar un filtro de cumplimiento previo a representar",
        ],
        def_simple="Representar a un proveedor extranjero es ser su socio local: encuentras compradores, los atiendes en su idioma y mercado, y cuidas que la venta sea posible, rentable y legal para ambos lados.",
        def_formal="La representación comercial internacional es la actividad de un intermediario establecido en un Estado que promueve, negocia o distribuye bienes o servicios de un proveedor establecido en otro, bajo un contrato de agencia, distribución, comisión o referido, sujeto a la ley elegida por las partes o determinada por las reglas de conflicto, a los términos de entrega y reparto de riesgos pactados, a los instrumentos de pago acordados y a las normas imperativas de cumplimiento aplicables en ambos Estados, incluidas las de sanciones económicas y de responsabilidad penal de las personas jurídicas por cohecho.",
        conceptos=[
            ("agente internacional", "intermediario que promueve o negocia en nombre y por cuenta del proveedor, sin comprar ni revender la mercadería"),
            ("distribuidor internacional", "comprador independiente que adquiere para revender en su territorio, con su propio riesgo de inventario y precio"),
            ("Incoterms 2020", "reglas de la Cámara de Comercio Internacional que distribuyen entre vendedor y comprador tareas, costos y riesgos de entrega"),
            ("transferencia de riesgo", "momento y lugar a partir de los cuales el comprador soporta la pérdida o el daño de la mercadería"),
            ("compraventa internacional (CISG)", "convención de Naciones Unidas que regula ciertos contratos de compraventa entre partes de Estados contratantes salvo exclusión"),
            ("instrumento de pago", "mecanismo para cobrar una venta, como pago anticipado, carta de crédito, cobranza documentaria o cuenta abierta"),
            ("costo puesto en destino", "suma de todo lo pagado hasta dejar la mercadería disponible para venta en el país de destino, sin los impuestos recuperables"),
            ("sanciones económicas", "restricciones impuestas por Estados u organismos sobre transacciones con personas, países o sectores"),
            ("debida diligencia de terceros", "verificación previa de identidad, propiedad, reputación y riesgo de un socio, agente o proveedor"),
        ],
        fundamentos=[
            "La primera decisión es la figura contractual. El agente promueve y negocia por cuenta del proveedor; no compra la mercadería, no corre riesgo de inventario ni de crédito, y su ingreso es una comisión. El distribuidor compra, asume el riesgo de inventario, fija su precio de reventa y obtiene su margen entre ambos. El comisionista, según la legislación, puede actuar en nombre propio por cuenta ajena. Estas diferencias no son semánticas: determinan quién responde ante el cliente, quién carga con la cobranza, quién responde por las garantías y qué ocurre al terminar la relación. La economía de los costos de transacción lo expresa así: cada figura reparte de modo distinto el riesgo, el control y el costo de coordinarse, y lo relevante es elegir la que menos pierde para el producto y el mercado concretos.",
            "La elección entre agente y distribuidor depende de tres variables. El proveedor desea control sobre el precio, la marca y la información del cliente cuando el producto es complejo y requiere servicio técnico; prefiere un agente. Desea transferir riesgo y capital de trabajo cuando el mercado es incierto y pequeño; prefiere un distribuidor. El intermediario, por su parte, debe decidir cuánto capital puede inmovilizar y cuánta dependencia de un solo proveedor tolera. La relación de agencia plantea el problema clásico de alinear intereses cuando una parte actúa por cuenta de otra y la información no es simétrica, descrito por la teoría de los costos de agencia, y la respuesta contractual es combinar comisión, metas verificables y obligaciones de informar.",
            "El contrato de representación internacional debe fijar territorio, exclusividad, duración, causas y efectos de la terminación, comisión y base de cálculo, obligaciones de informar, uso de marcas, confidencialidad, ley aplicable y modo de resolver disputas. La terminación es el punto de mayor conflicto: un representante que durante años desarrolló una cartera puede reclamar compensación cuando el proveedor termina el contrato y se queda con los clientes. Algunos ordenamientos, como la Unión Europea mediante su directiva sobre agentes comerciales, reconocen derechos de indemnización o compensación por clientela; esa regla no se traslada automáticamente a Chile ni a otros países, pero ilustra qué riesgos hay que negociar antes de invertir en un mercado.",
            "Los Incoterms 2020 son reglas de la Cámara de Comercio Internacional que se incorporan al contrato por referencia. Existen once, divididas en las que sirven para cualquier modo de transporte, como EXW, FCA, CPT, CIP, DAP, DPU y DDP, y las que sólo se aplican al transporte marítimo y fluvial, como FAS, FOB, CFR y CIF. Cada una dice quién contrata el transporte, quién lo paga, hasta dónde, quién gestiona la exportación y la importación y cuándo el riesgo pasa del vendedor al comprador. Es esencial indicar la versión y el lugar designado, y no mezclar términos marítimos con transporte en contenedor sin entender qué pierde el comprador con ello.",
            "Los Incoterms no regulan todo lo que se les atribuye. No determinan la transferencia de la propiedad, no fijan el precio ni la forma de pago, no definen las consecuencias del incumplimiento ni la ley aplicable, y no sustituyen el contrato de transporte ni el de seguro. Un intermediario que dice «FOB» al cliente sin explicar que el riesgo pasa cuando la mercadería está a bordo, que debe contratar flete y seguro, y que debe nacionalizarla, vende una cifra incompleta. Una buena propuesta traduce la regla al flujo real de dinero y responsabilidad del comprador: qué paga y cuándo, qué puede reclamar y a quién, y qué documentos necesita. La diferencia entre lo que el término regula y lo que no regula es la fuente más común de disputas entre vendedor y comprador.",
            "La convención de compraventa internacional de mercaderías, conocida por su sigla en inglés CISG, es un tratado que aplica, en general, a compraventas entre partes con establecimientos en Estados distintos cuando esos Estados son contratantes o cuando las reglas de derecho internacional privado conducen a la ley de un Estado contratante. Excluye, entre otras materias, ciertas ventas a consumidores y no regula la validez del contrato ni la propiedad. Las partes pueden excluir su aplicación o modificar sus efectos mediante una cláusula expresa. Para el intermediario, la pregunta práctica es doble: ¿rige la convención en ambos países y se ha excluido?, y ¿qué ley rige el contrato de agencia o distribución, que la convención no regula porque no es una compraventa?",
            "El riesgo de pago es el segundo gran cambio. En el comercio internacional el comprador y el vendedor suelen no conocerse y los recursos judiciales son lentos y caros. Los instrumentos van de menor a mayor protección para el vendedor: la cuenta abierta confía en el comprador; la cobranza documentaria usa bancos como intermediarios de documentos; la carta de crédito añade el compromiso del banco emisor, y confirmada, de un banco del país del vendedor; el pago anticipado traslada el riesgo al comprador. Cada nivel de protección encarece la operación y reduce la competitividad. Un agente que cobra comisión sobre ventas cobradas debe conocer el instrumento, porque de él depende cuándo y si cobrará.",
            "El costo puesto en destino o landed cost es la herramienta que permite al cliente local comparar una oferta extranjera con una local. Suma al precio de la mercadería en la condición pactada el flete internacional, el seguro, los derechos de aduana, otros impuestos no recuperables, los gastos portuarios, el agente de aduana, el transporte interno y el costo del dinero inmovilizado. Los impuestos que luego se recuperan, como el impuesto al valor agregado cuando es crédito fiscal, no integran el costo económico, pero sí la caja que debe financiarse. Omitir cualquiera de esos componentes produce la ilusión de una oferta barata que el cliente descubre sólo cuando llega el contenedor.",
            "El cumplimiento es hoy un requisito de acceso, no un trámite. Representar a un proveedor extranjero obliga a verificar que ni él ni sus propietarios figuren en listas de sanciones relevantes para las operaciones, que el producto no esté sujeto a restricciones de exportación o de uso dual, y que las comisiones no se conviertan en vehículo de pagos indebidos a funcionarios. La {n:ley-20393} establece la responsabilidad penal de las personas jurídicas por ciertos delitos, entre ellos los de cohecho y lavado de activos, y por eso una empresa chilena que opera con agentes y terceros necesita un modelo de prevención y debida diligencia de socios. El texto vigente debe contrastarse siempre, pues ha sido modificado.",
            "Por último, el intermediario internacional debe decidir cómo prospecta. La prospección en el exterior exige entender el canal local, el idioma comercial, el calendario de ferias y la regulación del producto. Las ferias, las cámaras de comercio y las agencias de promoción de exportaciones del propio Estado son fuentes de contacto, pero un contacto no es una calificación: se evalúa la capacidad del comprador, su historial de pago y la existencia real del negocio antes de dedicar tiempo o de presentar al proveedor. El primer pedido pequeño con pago asegurado vale más que una promesa de gran volumen sin instrumento de pago. Conviene además dejar por escrito qué se promete al proveedor sobre el mercado y qué no, para no comprometer volúmenes que dependen de factores que nadie controla.",
        ],
        distinciones=[
            ("Agente no es distribuidor", "el agente no compra ni revende y cobra comisión; el distribuidor compra, asume inventario y obtiene un margen"),
            ("Incoterm no es contrato de compraventa", "fija entrega, costos y riesgos de transporte, pero no precio, pago, propiedad ni consecuencias del incumplimiento"),
            ("Transferencia de riesgo no es transferencia de propiedad", "puede pasar el riesgo al comprador y la propiedad seguir en el vendedor hasta el pago, según la ley aplicable"),
            ("CISG no regula el contrato de agencia", "aplica a la compraventa, no al marco de representación entre proveedor e intermediario"),
            ("Costo puesto en destino no es precio de lista", "agrega fletes, seguros, derechos, gastos y costo financiero"),
            ("Carta de crédito no es garantía de buen negocio", "protege el pago contra documentos conformes, no la calidad de la mercadería ni la solvencia del comprador sobre contratos distintos"),
            ("Ley chilena de prevención no es lista de verificación", "exige un modelo de prevención adecuado, que debe contrastarse con el texto vigente"),
        ],
        metodo=[
            "definir el producto, el mercado y la figura contractual adecuada, agente, distribuidor o comisionista, y sus consecuencias",
            "hacer la debida diligencia del proveedor y de sus propietarios, incluidas sanciones, reputación y capacidad de entrega",
            "negociar los términos clave: territorio, exclusividad, terminación y compensación, ley aplicable y solución de disputas",
            "elegir el Incoterm 2020 y el lugar designado y traducirlo a costos y riesgos reales del comprador",
            "determinar si la convención de compraventa internacional aplica y decidir si se excluye o se complementa",
            "calcular el costo puesto en destino y compararlo con alternativas locales en la misma condición",
            "seleccionar el instrumento de pago por costo esperado y por riesgo y condicionar la comisión al cobro",
            "documentar el cumplimiento: modelo de prevención, controles de terceros y registro de decisiones",
        ],
        matriz_intro="Las decisiones internacionales combinan riesgo comercial, riesgo jurídico y riesgo de cumplimiento. Cada fila indica la evidencia que se pide antes de actuar.",
        matriz=[
            ("El proveedor pide exclusividad total sin metas", "aceptar con metas, plazo y causales de terminación equilibradas", "hay compensación por clientela y reversión pactadas", "se inmoviliza el territorio sin garantía de retorno"),
            ("El comprador no ofrece garantías y exige cuenta abierta", "solicitar carta de crédito o pago parcial anticipado", "se calculó el costo esperado de cada instrumento", "se vende a crédito a un comprador desconocido y no se cobra"),
            ("Se usa un término marítimo para carga en contenedor", "cambiar al término adecuado, como FCA", "el modo de transporte real es multimodal", "los riesgos se asignan en un punto que no se controla"),
            ("Ambas partes están en Estados contratantes y no hubo exclusión", "asumir que la convención aplica y redactar el contrato en consecuencia", "se verificó el estado de cada país", "se descubre en la disputa que rige una ley no prevista"),
            ("El socio extranjero figura en una lista de sanciones relevante", "no operar y escalar a cumplimiento", "se verificó en listas oficiales vigentes", "se incurre en responsabilidad y se pierde acceso a bancos"),
            ("La oferta DDP parece cara frente a FOB", "comparar landed cost completo y costo de gestión", "se contabilizó flete, seguro, derechos, gastos y financiamiento", "se elige la opción barata en papel y cara en realidad"),
            ("Un tercero sugiere pagar una comisión adicional a un funcionario", "rechazar, documentar y reportar", "existe política de cero tolerancia y canal de denuncia", "la empresa responde penalmente y el contrato se vicia"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina representa en Chile a un fabricante extranjero ficticio de máquinas de embalaje (datos sintéticos). Un cliente chileno cotiza 8 máquinas a 40.000 dólares en FOB. Flete marítimo 3.200 dólares; seguro de 0,4 % sobre el 110 % del valor CFR; derecho ad valorem supuesto de 6 % sobre el valor CIF (en la práctica puede ser menor por tratados: se contrasta con la aduana); agente de aduana 450, gastos portuarios 380 y transporte interno 620 dólares; IVA de 19 % recuperable como crédito fiscal. El proveedor ofrece también una cotización DDP de 52.000 dólares. Calcula el valor CIF, el costo puesto en destino y compara con la oferta DDP.",
            pasos=[
                "Valor CFR = FOB + flete = 40.000 + 3.200 = 43.200 dólares.",
                "Seguro = 0,4 % × 110 % × 43.200 = 0,004 × 47.520 = 190,08 dólares. Valor CIF = 43.200 + 190,08 = 43.390,08 dólares.",
                "Derecho ad valorem = 6 % × 43.390,08 = 2.603,40 dólares.",
                "Gastos locales = 450 + 380 + 620 = 1.450 dólares.",
                "Costo puesto en destino, sin IVA recuperable = 43.390,08 + 2.603,40 + 1.450 = 47.443,48 dólares, es decir 5.930,44 por máquina.",
                "Para la caja, el IVA sobre la base de 45.993,48 (CIF más derecho) es 8.738,76 dólares; se financia hasta recuperarlo, aunque no sea costo económico.",
                "La oferta DDP de 52.000 supera al costo calculado en 52.000 − 47.443,48 = 4.556,52 dólares, que equivale a 9,6 % del costo puesto en destino.",
            ],
            resultado="La compra bajo FOB cuesta al cliente 47.443,48 dólares puestos en destino frente a 52.000 bajo DDP: la oferta DDP incluye un sobreprecio de 9,6 % por trasladar al vendedor el flete, el seguro, los trámites y el riesgo hasta el lugar convenido. El cliente decide entre pagar ese 9,6 % para no gestionar la importación o asumir la gestión con ayuda del agente de aduana. Para el intermediario, la comisión se pacta sobre un precio base conocido, FOB o DDP, y la propuesta nunca omite el cálculo completo, porque el cliente que descubre costos tras la compra culpa a quien se los presentó incompletos.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina cobra una comisión de 4 % sobre las ventas efectivamente cobradas por el proveedor. Una venta de 40.000 dólares puede pactarse con tres instrumentos. Cuenta abierta a 60 días: probabilidad de impago de 4 %. Cobranza documentaria: 2 % de impago más comisión bancaria de 0,5 %. Carta de crédito confirmada: costo de 1,4 %, más 0,3 % de riesgo residual. En los tres casos hay un costo financiero de 60 días con tasa anual de 9 % sobre año de 360 días. Las probabilidades son supuestos sintéticos que deben reemplazarse por datos del mercado. Calcula el costo esperado de cada instrumento y la comisión esperada del agente.",
            pasos=[
                "Costo financiero común = 40.000 × 9 % × 60 / 360 = 600 dólares.",
                "Cuenta abierta: pérdida esperada = 4 % × 40.000 = 1.600; costo total esperado = 1.600 + 600 = 2.200, o 5,5 % de la venta.",
                "Cobranza documentaria: pérdida esperada = 2 % × 40.000 = 800; comisión bancaria = 0,5 % × 40.000 = 200; costo total = 800 + 200 + 600 = 1.600, o 4,0 %.",
                "Carta de crédito confirmada: costo = 1,4 % × 40.000 = 560; riesgo residual = 0,3 % × 40.000 = 120; costo total = 560 + 120 + 600 = 1.280, o 3,2 %.",
                "Comisión del agente si la venta se cobra: 4 % × 40.000 = 1.600 dólares. Comisión esperada con cuenta abierta: 1.600 × (1 − 0,04) = 1.536; con cobranza: 1.568; con carta de crédito: 1.595,2.",
            ],
            resultado="La carta de crédito confirmada es el instrumento más barato en costo esperado (3,2 %) aunque tenga costo directo explícito, porque reduce más la pérdida esperada de lo que cuesta. La cuenta abierta, en apariencia gratuita, es la más cara con 5,5 %. Para el agente la diferencia es menor (1.536 contra 1.595,2 dólares), pero su relación con el proveedor depende de cuántas ventas realmente se cobran. Con estos supuestos recomienda carta de crédito para clientes nuevos y cuenta abierta sólo tras historial de pago documentado.",
        ),
        codigo=dict(
            titulo="Costo puesto en destino y costo esperado por instrumento de pago",
            lenguaje="python",
            fuente='''def landed(fob, flete, arancel=0.06, seg_tasa=0.004, locales=(450, 380, 620), iva=0.19):
    cfr = fob + flete
    seguro = seg_tasa * 1.10 * cfr
    cif = cfr + seguro
    derecho = arancel * cif
    costo = cif + derecho + sum(locales)
    return dict(cif=round(cif, 2), derecho=round(derecho, 2),
                costo=round(costo, 2), iva_caja=round(iva * (cif + derecho), 2))

res = landed(40000, 3200)
print(res, "por maquina", round(res["costo"] / 8, 2))
ddp = 52000
print("sobreprecio DDP", round(ddp - res["costo"], 2),
      round(100 * (ddp - res["costo"]) / res["costo"], 1), "%")

venta, tasa, dias, com = 40000, 0.09, 60, 0.04
financiero = venta * tasa * dias / 360
instrumentos = {
    "cuenta abierta": venta * 0.04,
    "cobranza": venta * 0.02 + venta * 0.005,
    "carta de credito": venta * 0.014 + venta * 0.003,
}
for nombre, costo in instrumentos.items():
    total = costo + financiero
    p_cobro = 1 - {"cuenta abierta": 0.04, "cobranza": 0.02, "carta de credito": 0.003}[nombre]
    print(nombre, round(total), round(100 * total / venta, 1), "%",
          "comision esperada", round(com * venta * p_cobro, 1))''',
            explicacion="La función landed reproduce el ejemplo resuelto, separando el costo económico del IVA que sólo afecta la caja, y compara con la oferta DDP. El segundo bloque calcula el costo esperado de cada instrumento de pago y la comisión esperada del agente, que depende de la probabilidad de cobro. Los parámetros del arancel, el seguro y las probabilidades de impago son supuestos: antes de usarlos en una propuesta real se reemplazan por datos de aduana, del banco y del historial del comprador.",
        ),
        glosario=[
            ("agente comercial internacional", "international commercial agent", "intermediario que promueve y negocia por cuenta de un proveedor extranjero sin comprar la mercadería"),
            ("distribuidor", "distributor", "comprador independiente que revende en su territorio asumiendo inventario y precio"),
            ("términos de comercio internacional", "Incoterms", "reglas de la Cámara de Comercio Internacional sobre entrega, costos y riesgos"),
            ("costo puesto en destino", "landed cost", "suma de costos hasta que la mercadería queda disponible en el país de destino"),
            ("carta de crédito", "letter of credit", "compromiso bancario de pagar contra documentos conformes"),
            ("cobranza documentaria", "documentary collection", "uso de bancos para entregar documentos contra pago o aceptación"),
            ("arancel ad valorem", "ad valorem duty", "derecho de aduana calculado como porcentaje del valor aduanero"),
            ("sanciones económicas", "economic sanctions", "restricciones de transacciones con personas, países o sectores"),
            ("debida diligencia de terceros", "third-party due diligence", "verificación previa de identidad, propiedad y riesgo de un socio"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "derecho aplicable, arbitraje, contratos internacionales y responsabilidad penal de personas jurídicas"),
            ("finance-and-banking-evolution-program", "instrumentos de pago internacional, tipo de cambio y financiamiento del comercio"),
            ("commerce-operating-system", "operación logística, aduanera y de documentos del flujo de importación"),
            ("modern-business-creation-program", "estructura de una empresa importadora o de representación y su modelo de negocio"),
        ],
        casos=[
            ("básico", "Un fabricante extranjero ofrece a Ruta Andina representar su línea de equipos y pide que el pago de la comisión se haga recién cuando la empresa recupere el 100 % de la inversión inicial de marketing.", "Una condición así traslada todo el riesgo al representante. Se negocia comisión sobre ventas cobradas con calendario fijo, fondos de marketing compartidos con meta y una cláusula de terminación con compensación por la cartera desarrollada. Si el proveedor no acepta ningún equilibrio, se rechaza la representación."),
            ("intermedio", "Un cliente chileno compara dos ofertas: una local por 55.000 dólares con entrega inmediata y una extranjera DDP por 52.000 dólares con 90 días de plazo. Calcula que ahorra 3.000 dólares.", "La comparación debe ser en las mismas condiciones. Se agrega el costo de financiar 90 días de inventario ausente, el riesgo de demora, la garantía y el servicio técnico local. Con una tasa anual de 9 %, 90 días de inmovilización sobre 52.000 cuestan unos 1.170 dólares, que con los demás costos reducen o eliminan el ahorro. Se presenta el cuadro completo y se deja la decisión al cliente."),
            ("avanzado", "Un posible socio extranjero propone que Ruta Andina facture «honorarios de gestión» más altos de lo habitual y que de ese monto se entregue una parte a «un contacto» que facilitaría la autorización de ingreso del producto.", "Se rechaza y se documenta: esa estructura es una señal de pago indebido a un funcionario y puede constituir cohecho, con consecuencias para la persona jurídica según {n:ley-20393}. Se informa al encargado de prevención, se suspende la relación hasta aclarar la debida diligencia y se conserva el registro. Una comisión legítima remunera un servicio real y verificable, nunca una influencia."),
        ],
        riesgos=[
            ("Jurídico", "La ley aplicable al contrato de agencia o distribución, la terminación sin compensación y la responsabilidad penal de la persona jurídica por actos de terceros ({n:ley-20393}) se resuelven antes de la firma; el marco de mandato y comisión se encuentra en {n:codigo-comercio} y se contrasta con asesoría jurídica."),
            ("Ético", "Aceptar pagos a intermediarios sin servicio real, ocultar el origen de los fondos o presentar información incompleta de costos al cliente local rompe la lealtad hacia ambas partes."),
            ("Comercial", "Representar un producto sin certificaciones locales, sin soporte posventa o con un Incoterm inadecuado genera reclamos que el intermediario termina absorbiendo."),
            ("Reputacional", "Una operación con un socio sancionado o con un pago sospechoso puede cerrar el acceso a bancos y a otros proveedores aunque la sanción no sea del país del intermediario."),
            ("Financiero", "El riesgo de pago, el tipo de cambio y el capital inmovilizado pueden convertir una comisión atractiva en una pérdida si no se calcula el costo esperado."),
        ],
        ejercicios=[
            "Elige un producto de importación y calcula su costo puesto en destino bajo FOB y bajo DDP con valores supuestos, indicando cuáles verificarías en fuentes oficiales.",
            "Redacta un cuadro de una página que explique a un cliente qué asume bajo EXW, FCA, FOB, CIF y DDP, incluido el momento en que pasa el riesgo.",
            "Determina para dos pares de países hipotéticos si la convención de compraventa aplica y propón la cláusula de exclusión o de aceptación.",
            "Calcula el costo esperado de cuenta abierta, cobranza y carta de crédito con tus propias probabilidades y justifica cada una con una fuente o un supuesto declarado.",
            "Escribe una cláusula de terminación con compensación para un agente exclusivo y explica qué cambiaría si fuera un distribuidor.",
            "Elabora un cuestionario de debida diligencia de un proveedor extranjero con diez preguntas y los documentos que exigiría.",
            "Redacta los criterios con que el intermediario rechaza una representación por riesgo de cumplimiento y cómo lo comunica sin acusar.",
        ],
        errores=[
            ("Citar un Incoterm sin versión ni lugar designado", "Escribe regla, lugar y versión, por ejemplo FCA con ciudad designada y Incoterms 2020."),
            ("Usar FOB o CIF para carga en contenedor", "Usa FCA o CIP cuando la entrega es en un terminal y no a bordo."),
            ("Creer que el Incoterm define la propiedad y el pago", "Regula esos puntos en el contrato; el término sólo reparte entrega, costos y riesgo."),
            ("Comparar precios de lista sin costo puesto en destino", "Calcula todos los componentes y compara en igual condición."),
            ("Vender a crédito a un comprador desconocido", "Calcula el costo esperado por instrumento y exige garantía proporcional al riesgo."),
            ("Suponer que la ley europea de agentes aplica en Chile", "Contrasta la ley aplicable y negocia expresamente la compensación por terminación."),
            ("Postergar la debida diligencia hasta después de firmar", "Hazla antes de representar y repítela periódicamente."),
        ],
        rubrica=[
            ("Estructura de la representación", "20 %", "elige la figura, territorio, exclusividad y terminación con justificación"),
            ("Incoterms y convención", "25 %", "asigna riesgos y costos correctamente y determina la aplicación de la CISG"),
            ("Cálculo económico", "30 %", "obtiene el costo puesto en destino y el costo esperado de pago con cifras verificables"),
            ("Cumplimiento y ética", "25 %", "aplica debida diligencia, rechaza pagos indebidos y documenta decisiones"),
        ],
        preguntas=[
            "¿Qué diferencia práctica hay entre un agente y un distribuidor para el riesgo de inventario y el de cobranza?",
            "¿Qué materias no regulan los Incoterms 2020 y por qué importa para el intermediario?",
            "¿Cómo se determina si la convención de compraventa internacional aplica y cómo se excluye?",
            "¿Qué componentes integran el costo puesto en destino y cuáles se excluyen del costo económico?",
            "¿Por qué la carta de crédito puede ser el instrumento de menor costo esperado aunque tenga costo explícito?",
            "¿Qué señales de una comisión inusual obligan a escalar a cumplimiento?",
        ],
        normas=["ley-20393", "codigo-comercio"],
        refs=[("icc-incoterms", "reparto-de-riesgos"), ("uncitral-cisg", "contrato-compraventa-internacional"), ("ec-agentes-86-653", "indemnizacion-clientela"), ("williamson", "costos-de-transaccion")],
    ),
]
