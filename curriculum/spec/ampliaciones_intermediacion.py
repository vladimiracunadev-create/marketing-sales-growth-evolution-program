# -*- coding: utf-8 -*-
"""Ampliaciones de intermediación comercial, representación y venta especializada.

Complementan las ampliaciones A–U sin alterar la numeración del currículo. Cada
entrada se incorpora a su clase principal y remite por referencia cruzada a la
especialización «Intermediación comercial, representación y venta especializada»
(`curriculum/specializations/intermediacion-comercial-y-venta-especializada/`,
clases 01–12 y laboratorios 01–10), donde se desarrolla el tema completo. La
teoría financiera, jurídica y empresarial profunda se deriva a los programas
hermanos y no se reproduce aquí. Todos los datos de Ruta Andina son sintéticos.
"""

from spec.ampliaciones_integrales import ia, metrica

ESPECIALIZACION = "intermediacion-comercial-y-venta-especializada"

AMPLIACIONES_INTERMEDIACION = {
    "23.02": [dict(
        eje="V", titulo="Roles comerciales de intermediación: agente, comisionista, representante y distribuidor",
        conceptos=[
            ("agente comercial", "persona o empresa independiente que promueve y negocia operaciones en nombre de un principal de forma estable, sin comprar la mercadería"),
            ("comisionista", "quien ejecuta operaciones por cuenta de otro, a menudo en nombre propio, y cobra una comisión por el encargo"),
            ("distribuidor", "empresa que compra para revender, asume inventario y riesgo de crédito y fija su propio precio de venta"),
            ("principal", "empresa que encarga la comercialización y responde por el producto, el precio y el cumplimiento frente al cliente"),
            ("riesgo de la operación", "pérdida posible por impago, devolución, inventario o variación de precio y cambio; define quién es intermediario y quién es revendedor"),
        ],
        teoria=[
            "Un rol comercial de intermediación se distingue por cuatro preguntas y no por su nombre de cargo: quién contrata con el cliente final, quién es dueño de la mercadería, quién asume el riesgo de impago o devolución y cómo se remunera. El agente promueve y negocia, pero el contrato lo firma el principal; el comisionista ejecuta por encargo; el distribuidor compra y revende con su propio margen; el ejecutivo en nómina vende con sueldo y variable dentro de una relación laboral. Confundirlos produce errores de diseño: pagar margen a quien sólo debía cobrar comisión, o pedir lealtad de empleado a un agente independiente.",
            "La clase 02 describe roles dentro de la organización comercial; esta ampliación agrega los roles que operan afuera de la nómina o en su frontera. La especialización de intermediación desarrolla el mapa completo de veinte profesiones, sus modalidades y herramientas; aquí basta una regla de decisión: elegir el rol según el control que se necesita, el riesgo que se quiere transferir y la capacidad real de cada parte. La calificación jurídica de una relación depende del contrato y de los hechos, no de la etiqueta; el programa integral-legal-studies-program trata ese análisis y debe consultarse antes de formalizar un esquema.",
            "El rol también determina la información que se comparte y la supervisión posible. Un agente independiente organiza su tiempo y puede representar a otros principales, por lo que la empresa no puede imponer horarios ni exigir exclusividad sin pactarla; un empleado sí responde a instrucciones. Cuando la empresa quiere control de agenda y exclusividad de hecho sobre una persona pagada sólo por comisión, el esquema se vuelve riesgoso y debe revisarse antes de operar. Un buen diseño deja por escrito alcance, territorio, productos, límites de autoridad y cómo se resuelven los conflictos.",
        ],
        marco=[
            ("Quién contrata con el cliente", "principal, agente o distribuidor", "verificar en el contrato y en la factura quién figura como vendedor"),
            ("Propiedad y riesgo", "quién compra y quién soporta inventario, impago y devolución", "asignar riesgo a la parte que mejor puede controlarlo"),
            ("Remuneración", "comisión, margen, honorario o sueldo con variable", "comparar costo total por unidad vendida y por canal"),
            ("Autonomía y exclusividad", "grado de control sobre agenda y competidores", "pactar por escrito; no imponer por costumbre"),
            ("Derivación experta", "calificación jurídica o regulatoria del esquema", "consultar integral-legal-studies-program antes de formalizar"),
        ],
        actividad=dict(
            consigna="Ruta Andina quiere vender 40 licencias anuales de su software de agenda a CLP 120.000 cada una en una región nueva. Compara tres esquemas: agente independiente con comisión de 10 % sobre venta neta, comisionista con 10 % y distribuidor que compra a CLP 90.000 y revende a CLP 120.000. Calcula lo que recibe cada intermediario y decide cuál conviene si el principal quiere conservar la relación con el cliente.",
            pasos=["calcular la venta total y la remuneración de cada esquema", "identificar quién contrata con el cliente y quién asume el riesgo", "evaluar el control sobre la relación con el cliente", "recomendar con condiciones y derivar dudas jurídicas"],
            solucion="La venta total es 40 × 120.000 = CLP 4.800.000. El agente y el comisionista reciben 10 % = CLP 480.000; el distribuidor obtiene un margen de 30.000 por unidad, es decir CLP 1.200.000 (25 % del precio de venta), pero compra y asume inventario y cobranza. Si Ruta Andina quiere conservar el contacto con el cliente y el control del precio, conviene el agente: paga 480.000 sin transferir la relación. El distribuidor traslada riesgo de crédito y alcance regional a cambio de ceder precio final y cercanía con el cliente. La elección se condiciona a verificar la calificación jurídica del esquema y a documentar alcance, territorio y límites de autoridad.",
            evidencia="tabla comparativa de tres esquemas con cifras, asignación de riesgo y recomendación con condiciones",
            rubrica="30 % cálculo correcto de remuneración; 30 % asignación de riesgo y control; 25 % recomendación condicionada; 15 % derivación a la fuente jurídica",
        ),
        metricas=[metrica("ingreso neto retenido por canal de intermediación", "ingreso neto del principal después de comisiones o márgenes cedidos", "venta bruta atribuida al canal", "mensual y por trimestre", "ERP, contratos y registro de comisiones", "Dirección comercial", "compara cuánto del precio queda en la empresa según el rol usado", "no incorpora costo de servicio ni valor de la relación con el cliente")],
        ia=ia("comparar esquemas de intermediación y detectar vacíos de un borrador de política", "descripciones anonimizadas de roles, cifras sintéticas y reglas internas, sin contratos reales ni datos de terceros", "Compara estos tres esquemas por contratante frente al cliente, propiedad de la mercadería, riesgo de impago y remuneración. No emitas una calificación jurídica ni cites normas; lista preguntas que debe revisar un abogado.", "tabla de comparación y lista de preguntas abiertas", "el responsable comercial rehace los cálculos y un abogado revisa cualquier calificación del vínculo", "calificaciones jurídicas sin base, cifras no recalculadas y supuestos silenciosos", "comparación en hoja de cálculo y revisión por pares"),
        transferencias=["agente de ventas independiente en una región nueva", "representante de fabricantes con varias líneas", "distribuidor mayorista", "comisionista de un marketplace"],
        referencias=["23.01", "23.05", "22.07", "10.09"],
    )],
    "10.09": [dict(
        eje="W", titulo="Cláusulas de agencia: comisión, exclusividad, reversión y terminación",
        conceptos=[
            ("contrato de agencia", "acuerdo por el cual un agente promueve operaciones por cuenta de un principal durante un plazo, a cambio de una remuneración"),
            ("base de comisión", "monto sobre el cual se calcula la comisión, por ejemplo la venta neta cobrada y no devuelta"),
            ("exclusividad territorial", "compromiso de no designar a otro agente ni vender directamente en un territorio o segmento acordado"),
            ("reversión de comisión", "devolución o descuento de una comisión ya pagada cuando la venta se anula, se devuelve o no se cobra"),
            ("preaviso e indemnización", "plazo mínimo para terminar el vínculo y compensación que la ley o el contrato pueden reconocer al agente por la clientela aportada"),
        ],
        teoria=[
            "La clase 09 enseña a negociar términos y condiciones; esta ampliación aplica esa lógica a un contrato donde una de las partes cobra por resultados ajenos al control total. Cuatro cláusulas concentran los conflictos: la base de comisión (¿bruta o neta?, ¿devengada o cobrada?), la exclusividad (¿qué territorio, qué productos y qué excepciones?), la reversión (¿qué ocurre si el cliente devuelve o no paga?) y la terminación (¿con qué plazo, con qué compensación y qué sucede con las comisiones de operaciones en curso?). Cada una debe quedar redactada con cifras, fechas y ejemplos, no con frases abiertas como «ventas razonables».",
            "Negociar con un agente exige separar intereses de posiciones. El agente busca ingreso estable y reconocimiento por la clientela que construye; el principal busca costo variable, control de marca y libertad de reorganizar su canal. Una zona de acuerdo posible combina comisión menor con comisión de renovación, exclusividad condicionada a un mínimo de actividad y preaviso proporcional a la antigüedad. El ejercicio también debe anticipar el incumplimiento: qué se hace si el agente no alcanza el mínimo, o si el principal vende directo dentro del territorio exclusivo.",
            "Este material enseña diseño de cláusulas como restricción de negociación, no redacta contratos ni sustituye el consejo de un abogado. Las normas mercantiles y de agencia varían por país y pueden reconocer derechos que el contrato no puede renunciar, por ejemplo una compensación por clientela en ciertos regímenes. La teoría jurídica corresponde a integral-legal-studies-program; la especialización de intermediación desarrolla el mandato, la comisión mercantil y la agencia con ejercicios de lectura de cláusulas, y aquí se refiere al texto vigente que cada negociador debe contrastar.",
        ],
        marco=[
            ("Base y momento de la comisión", "venta neta devengada o cobrada", "definir con fórmula y ejemplo numérico"),
            ("Exclusividad", "territorio, productos, excepciones y venta directa", "condicionar a un mínimo de actividad verificable"),
            ("Reversión", "devoluciones, notas de crédito e impagos", "fijar ventana y regla de compensación en el siguiente pago"),
            ("Terminación", "preaviso, compensación y comisiones en curso", "verificar la norma imperativa aplicable"),
            ("Resolución de conflictos", "escalamiento, mediación y ley aplicable", "dejar evidencia y orden de escalamiento antes del conflicto"),
        ],
        actividad=dict(
            consigna="Ruta Andina contrata a un agente con comisión de 8 % sobre venta neta cobrada, con reversión por devoluciones dentro de 60 días. En el mes, el agente cerró ventas brutas por CLP 12.000.000 y se pagaron comisiones provisorias de CLP 960.000 (8 % de lo bruto). Después hubo devoluciones y notas de crédito por CLP 1.500.000. Determina la comisión correcta y el ajuste.",
            pasos=["calcular la venta neta", "aplicar el porcentaje pactado a la base correcta", "comparar con lo pagado", "redactar la regla de compensación y registrar la evidencia"],
            solucion="La venta neta es 12.000.000 − 1.500.000 = CLP 10.500.000. La comisión correcta es 8 % × 10.500.000 = CLP 840.000. Como se pagaron 960.000, hay un exceso de CLP 120.000 (8 % de las devoluciones) que se compensa en el siguiente pago, no se cobra con apremio. La cláusula debe decir la base (neta), la ventana (60 días), el método de compensación y el plazo para informar el cálculo al agente. También conviene un ejemplo numérico anexo para evitar disputas.",
            evidencia="cálculo de comisión neta, regla de compensación redactada y anexo con ejemplo numérico",
            rubrica="30 % cálculo; 30 % redacción precisa de base y reversión; 25 % criterio de compensación; 15 % referencia a norma y asesoría",
        ),
        metricas=[metrica("comisiones con disputa por base de cálculo", "liquidaciones de comisión reclamadas por el agente", "liquidaciones emitidas", "mensual", "registro de liquidaciones y reclamos", "Administración de contratos", "señala cláusulas ambiguas que conviene reescribir", "no mide el valor del agente ni distingue reclamos fundados de infundados")],
        ia=ia("revisar un borrador de cláusulas y listar ambigüedades de lectura", "texto anonimizado del borrador, ejemplos numéricos y política interna, sin datos de terceros", "Lee este borrador y lista las frases que admiten dos lecturas sobre base de comisión, exclusividad, reversión y terminación. Propón un ejemplo numérico para cada una. No des opinión legal ni cites normas.", "lista de ambigüedades y ejemplos numéricos", "un abogado revisa cada cláusula y el área comercial recalcula los ejemplos", "citas normativas inventadas, lecturas incorrectas y exposición de contratos reales", "revisión cruzada con checklist de cláusulas"),
        transferencias=["agente en una región nueva", "distribuidor con exclusividad", "afiliado con comisión por venta", "representante de un fabricante extranjero"],
        referencias=["10.01", "10.06", "23.05", "22.07"],
    )],
    "22.07": [dict(
        eje="X", titulo="Agentes, distribuidores y conflicto de canal",
        conceptos=[
            ("conflicto de canal", "tensión entre canales que compiten por el mismo cliente, territorio o precio"),
            ("registro de oportunidad", "regla que reconoce a un socio la propiedad temporal de una oportunidad que declaró primero"),
            ("canalización de ventas", "decisión de qué segmentos atiende cada canal según costo de servir y capacidad"),
            ("margen de canal", "diferencia entre el precio al que el fabricante vende al canal y el precio al cliente final"),
        ],
        teoria=[
            "La clase 07 compara canales directos e indirectos; la ampliación añade una regla operativa para convivir con agentes y distribuidores. Cada canal cumple flujos distintos (físico, de propiedad, de pago, de información, de promoción), y el conflicto aparece cuando dos canales reclaman la misma cuenta o venden a precios incompatibles. La solución rara vez es eliminar uno: se define quién atiende qué cuentas, qué precio rige y cómo se compensa a quien aportó la oportunidad.",
            "El registro de oportunidad es el mecanismo central. Reconoce al socio que declaró primero una oportunidad y fija una ventana, por ejemplo noventa días, tras la cual caduca si no hay avance. Debe acompañarse de criterios objetivos (cliente identificado, contacto, necesidad y fecha) y de una vía de apelación. Sin esas reglas, el registro se vuelve una herramienta para bloquear competidores, y el principal queda sin información sobre su propio pipeline.",
            "El análisis económico de canal exige comparar el margen que deja cada vía después de comisión, descuento y costo de servicio. La especialización de intermediación desarrolla los modelos de distribución, consignación, franquicia y licenciamiento; aquí interesa decidir con cifras, y documentar las reglas de conflicto antes de abrir el segundo canal. La teoría de canales y de contratos corresponde a commerce-operating-system y a integral-legal-studies-program.",
        ],
        marco=[
            ("Asignación de cuentas", "quién atiende qué segmento o territorio", "definir por criterio objetivo y publicar"),
            ("Registro de oportunidad", "propiedad temporal de una oportunidad declarada", "fijar ventana, evidencia mínima y apelación"),
            ("Política de precios", "precio de lista, descuento y precio al cliente final", "evitar que un canal compita con el precio del otro"),
            ("Compensación cruzada", "pago por oportunidad aportada pero cerrada por otro canal", "decidir antes del conflicto y con regla explícita"),
            ("Evaluación del canal", "margen, cumplimiento y calidad de servicio", "revisar trimestralmente con datos compartidos"),
        ],
        actividad=dict(
            consigna="Ruta Andina vende por canal directo a CLP 95.000 con costo de servir CLP 15.000, y vía distribuidor al que vende a CLP 70.000. El costo del producto es CLP 40.000. En un trimestre hay 20 cuentas disputadas: 12 fueron registradas por el distribuidor antes de que el equipo directo las contactara y 8 no. Define la regla y calcula el margen total según se respete o no el registro.",
            pasos=["calcular margen por unidad en cada canal", "asignar las cuentas según la regla de registro", "calcular el margen total y compararlo con la alternativa sin regla", "definir la compensación y la apelación"],
            solucion="Margen directo: 95.000 − 40.000 − 15.000 = CLP 40.000. Margen vía distribuidor: 70.000 − 40.000 = CLP 30.000. Respetando el registro, 12 cuentas van al distribuidor (12 × 30.000 = 360.000) y 8 al canal directo (8 × 40.000 = 320.000), total CLP 680.000. Si todas fueran directas el margen sería 800.000, pero se perdería el apoyo del distribuidor y se rompería la confianza del canal, con costo futuro. La regla recomendada reconoce el registro con evidencia, fija ventana de noventa días y define una compensación acordada si la cuenta se cierra por otra vía. Lo decide el principal con datos, no con presión del socio más grande.",
            evidencia="cálculo de márgenes por canal, regla de registro redactada y política de conflicto publicada",
            rubrica="30 % cálculo de márgenes; 30 % diseño de la regla; 25 % análisis del costo de ruptura; 15 % criterio de equidad",
        ),
        metricas=[metrica("oportunidades en disputa entre canales", "oportunidades reclamadas por dos canales en el período", "oportunidades registradas en total", "trimestral", "CRM con registro de oportunidades", "Channel Manager", "revela la salud de las reglas de asignación", "no mide la calidad de las oportunidades ni el valor de la relación con cada socio")],
        ia=ia("detectar solapamientos de cuentas entre canales", "extracto anonimizado de CRM con cuenta, canal, fecha de registro y etapa", "Identifica cuentas registradas por más de un canal y ordénalas por fecha de registro. No decidas la propiedad; lista la evidencia que falta para cada caso.", "lista de solapamientos con evidencia faltante", "el Channel Manager verifica cada caso con los registros originales", "propiedad atribuida por error y sesgo hacia el socio con más registros", "consulta directa en CRM y revisión de comité"),
        transferencias=["distribuidor regional frente a venta directa", "agente frente a marketplace", "franquiciado frente a canal online", "socio tecnológico frente a equipo propio"],
        referencias=["22.08", "22.09", "10.09", "23.05"],
    )],
    "15.11": [dict(
        eje="Y", titulo="Marketplaces, referidos y afiliación: economía por unidad y transparencia",
        conceptos=[
            ("comisión de marketplace", "porcentaje que la plataforma retiene por venta, con frecuencia más tarifas de pago, logística o publicidad"),
            ("programa de afiliación", "acuerdo por el cual un tercero recibe comisión por ventas o leads atribuidos a su enlace o código"),
            ("ventana de atribución", "período dentro del cual una venta se acredita al afiliado o referente"),
            ("divulgación de la relación comercial", "aviso claro de que quien recomienda recibe un pago o beneficio"),
        ],
        teoria=[
            "Vender en un marketplace cambia la economía antes que el marketing: se paga comisión por venta, tarifa de pago, a veces logística y publicidad interna, y se cede parte de la relación con el cliente. El cálculo útil es la contribución por unidad después de todos esos cargos y de la devolución esperada. Una venta con alto volumen y margen negativo no es crecimiento, y un canal rentable en precio de lista puede dejar de serlo con envíos gratuitos.",
            "La afiliación y los referidos agregan un tercero que cobra por el resultado. La ampliación enseña a fijar la comisión como porcentaje del margen soportable y no del deseo, a definir la ventana de atribución, a revertir la comisión cuando la venta se devuelve y a exigir divulgación clara de la relación comercial. Recomendar sin informar que se recibe un pago engaña al lector, y ese riesgo recae sobre la marca que paga la comisión además del afiliado.",
            "La especialización de intermediación extiende el tema a intermediación de servicios tecnológicos y profesionales, con casos de comisión, reventa y referido. La publicidad y la prueba social pertenecen a las partes de marketing digital; las obligaciones frente al consumidor corresponden a integral-legal-studies-program. Aquí el criterio es económico y ético: si el programa solo funciona ocultando una condición, debe rediseñarse.",
        ],
        marco=[
            ("Contribución por unidad", "precio menos costo, comisión, tarifas y devoluciones", "calcular antes de elegir el canal"),
            ("Comisión del afiliado", "porcentaje de la venta neta atribuida", "fijar tope por margen soportable"),
            ("Atribución", "ventana y regla para acreditar la venta", "documentar el criterio y su auditoría"),
            ("Divulgación", "aviso claro de la relación comercial", "exigir en contrato y verificar en las piezas"),
            ("Reversión", "ajuste por devolución o fraude", "definir antes de pagar la primera comisión"),
        ],
        actividad=dict(
            consigna="Ruta Andina vende un kit de agenda en un marketplace a CLP 50.000. El costo del kit es CLP 28.000; el marketplace cobra 12 % de comisión y 3 % de tarifa de pago. Además un afiliado recibe 8 % de la venta neta atribuida. Calcula la contribución por unidad con y sin afiliado y para 200 unidades.",
            pasos=["calcular comisión y tarifa del marketplace", "restar costo del producto", "agregar la comisión del afiliado", "decidir con la divulgación y la reversión como condiciones"],
            solucion="Comisión y tarifa: 12 % × 50.000 = 6.000 y 3 % × 50.000 = 1.500. Contribución sin afiliado: 50.000 − 28.000 − 6.000 − 1.500 = CLP 14.500 por unidad (29 %), es decir CLP 2.900.000 por 200 unidades. Con afiliado: 8 % × 50.000 = 4.000, por lo que la contribución cae a CLP 10.500 (21 %) y CLP 2.100.000 en 200 unidades. El afiliado es viable si genera ventas que no existirían sin él; si sólo atribuye ventas orgánicas, destruye CLP 800.000. Se aprueba con divulgación obligatoria, comisión revertida ante devolución y auditoría de atribución.",
            evidencia="tabla de contribución por unidad con y sin afiliado, regla de atribución y cláusula de divulgación",
            rubrica="30 % cálculo; 30 % análisis de incrementalidad; 25 % divulgación y reversión; 15 % decisión argumentada",
        ),
        metricas=[metrica("contribución por unidad en marketplace", "ventas netas menos costo, comisiones, tarifas y devoluciones", "unidades vendidas", "mensual y por canal", "reporte del marketplace y ERP", "E-commerce Manager", "compara rentabilidad real de cada plataforma", "no distingue ventas incrementales de ventas que ocurrirían igual")],
        ia=ia("simular escenarios de contribución por unidad y revisar textos de divulgación", "tarifas públicas, costos sintéticos y textos de piezas, sin datos de clientes", "Con estas tarifas y costos calcula contribución por unidad en tres escenarios de devolución. Revisa además si este texto de recomendación declara con claridad la relación comercial. No inventes tarifas.", "tabla de escenarios y observaciones sobre divulgación", "el analista recalcula con tarifas vigentes y un responsable revisa cada pieza", "tarifas desactualizadas y juicios sobre cumplimiento sin base normativa", "hoja de cálculo propia y revisión humana de piezas"),
        transferencias=["marketplace de productos físicos", "programa de afiliados de software", "referidos entre clientes", "plataforma de servicios profesionales"],
        referencias=["15.01", "14.13", "22.07", "23.05"],
    )],
    "23.05": [dict(
        eje="Z", titulo="Compensación por comisiones escalonadas, reversión y riesgos de incentivos",
        conceptos=[
            ("comisión escalonada", "esquema donde el porcentaje cambia por tramos de venta; cada tasa se aplica sólo al monto que cae en su tramo"),
            ("tasa efectiva", "comisión total dividida por la venta que la generó"),
            ("reversión", "ajuste que descuenta comisiones de ventas anuladas, devueltas o no cobradas"),
            ("incentivo perverso", "regla de pago que premia una conducta contraria al interés del cliente o de la empresa"),
        ],
        teoria=[
            "La clase 05 explica cómo se diseña la compensación variable; esta ampliación trabaja el caso de personas pagadas total o parcialmente por comisión, entre ellas agentes y representantes. Los esquemas más comunes son porcentaje fijo, escalonado por tramos, margen de intermediación, honorarios, retainers y success fees. Cada uno produce conductas distintas: la comisión fija estimula volumen, el escalonamiento estimula superar un umbral, y el pago por éxito puede inducir a cerrar a cualquier costo.",
            "La reversión es la parte menos visible y más disputada. Si la comisión se paga al firmar y la venta se devuelve, el sistema debe prever descuento del siguiente pago, ventana de reversión y tratamiento de ventas en renovación. Sin esas reglas, el agente cobra por ventas que no se sostienen y el principal absorbe la pérdida; con reglas poco claras, el agente desconfía y dedica esfuerzo a litigar su liquidación.",
            "El riesgo central es el incentivo que daña al cliente. Pagar más por vender un producto financiero con mayor costo, premiar ventas en los últimos días del mes o fijar cuotas inalcanzables crea presión indebida y conducta engañosa. La especialización de intermediación desarrolla un sistema de comisiones reproducible y el caso de rechazo responsable de una venta; la ética y la regulación de la venta se tratan en la clase 12 y en integral-legal-studies-program.",
        ],
        marco=[
            ("Esquema de pago", "porcentaje, tramos, margen, honorario o éxito", "elegir según conducta deseada y riesgo asumido"),
            ("Tasa efectiva", "comisión total sobre venta total", "calcular y comparar entre esquemas"),
            ("Reversión", "ajuste por devolución o impago", "fijar ventana y método de compensación"),
            ("Incentivos riesgosos", "premios que empujan a vender sin ajuste al cliente", "someter a prueba de interés del cliente"),
            ("Evidencia de pago", "liquidación reproducible con fórmula y datos", "entregar al agente con el detalle de cálculo"),
        ],
        actividad=dict(
            consigna="Ruta Andina paga a un agente: 6 % sobre los primeros CLP 10.000.000 de venta neta mensual, 9 % entre 10.000.000 y 20.000.000 y 12 % sobre lo que supere 20.000.000. El agente vendió CLP 26.000.000 y después se anularon ventas por CLP 2.000.000. Calcula la comisión inicial, la tasa efectiva y la comisión corregida.",
            pasos=["aplicar cada tasa a su tramo", "sumar y calcular la tasa efectiva", "recalcular con la venta neta", "revisar si el esquema genera incentivos riesgosos"],
            solucion="Comisión inicial: 6 % × 10.000.000 = 600.000; 9 % × 10.000.000 = 900.000; 12 % × 6.000.000 = 720.000; total CLP 2.220.000, tasa efectiva 8,5 %. Con venta neta de 24.000.000 la comisión es 600.000 + 900.000 + 12 % × 4.000.000 = 480.000, total CLP 1.980.000 (8,25 %). La reversión es de CLP 240.000, que se descuenta del siguiente pago. El tramo de 12 % puede empujar a cerrar ventas dudosas hacia fin de mes, por lo que conviene exigir calidad (por ejemplo, retención a noventa días) y no sólo volumen.",
            evidencia="liquidación con cálculo por tramo, reversión documentada y análisis de incentivos",
            rubrica="30 % cálculo; 25 % reversión; 25 % análisis de incentivos; 20 % comunicación clara de la liquidación",
        ),
        metricas=[metrica("tasa efectiva de comisión por intermediario", "comisiones pagadas netas de reversión", "venta neta atribuida", "mensual y por trimestre", "liquidaciones y ERP", "Dirección comercial y Finanzas", "compara el costo real de cada esquema de pago", "no mide la calidad de la venta ni el valor de la relación con el cliente")],
        ia=ia("recalcular liquidaciones y detectar casos atípicos de comisión", "tabla anonimizada de ventas, tramos y reversiones", "Recalcula las comisiones con estas reglas por tramo y marca las liquidaciones que difieren de la planilla. No expliques causas que no estén en los datos.", "recálculo y lista de diferencias", "Finanzas contrasta las diferencias con los documentos originales", "errores de redondeo, reglas mal interpretadas y datos personales de vendedores", "hoja de cálculo auditada y doble revisión"),
        transferencias=["agente por comisión escalonada", "ejecutivo de productos financieros", "afiliado con comisión de renovación", "distribuidor con bono por objetivo"],
        referencias=["23.01", "23.12", "22.08", "10.09"],
    )],
    "22.12": [dict(
        eje="AA", titulo="Representación y distribución en el exterior: riesgo, costo desembarcado y contrato",
        conceptos=[
            ("costo desembarcado", "costo total de dejar un producto en el mercado de destino: precio, flete, seguro, gastos de internación y gravámenes"),
            ("Incoterm", "término comercial internacional que reparte costos, riesgos y entrega entre vendedor y comprador"),
            ("representación de proveedor extranjero", "actividad de promover y vender en un mercado local los productos de un fabricante de otro país"),
            ("riesgo cambiario", "variación del resultado por movimientos del tipo de cambio entre costo y venta"),
        ],
        teoria=[
            "La clase 12 trata la expansión internacional; la ampliación se concentra en quien representa o distribuye productos de otro país. El cálculo central es el costo desembarcado, porque el precio de compra no es el costo real: se suman flete, seguro, gastos de internación y gravámenes, y se expresa todo en la moneda de venta. Un margen aparente de 40 % puede reducirse a la mitad al incorporar esos costos y el riesgo cambiario.",
            "El Incoterm es un lenguaje de reparto de riesgo y costos, no un contrato completo. FOB y CIF, por ejemplo, ubican de forma distinta el punto de traspaso de riesgo y quién contrata flete y seguro. El representante debe saber qué término rige para saber quién responde por daño en tránsito y quién paga qué. El contrato de compraventa internacional, las normas de comercio exterior y los requisitos aduaneros se tratan en programas hermanos y en la fuente oficial vigente de cada país.",
            "La relación con el proveedor extranjero también necesita reglas de exclusividad territorial, comisión, inventario, garantía, soporte y término. La especialización de intermediación incluye un proyecto de representación internacional con selección de proveedor, costo desembarcado, margen y plan de entrada. Las cifras aquí son sintéticas y el cálculo debe repetirse con tarifas y requisitos reales antes de decidir.",
        ],
        marco=[
            ("Costo desembarcado", "precio, flete, seguro, internación y gravámenes", "calcular en la moneda de venta"),
            ("Incoterm", "reparto de riesgo y costos", "confirmar qué cubre y quién responde"),
            ("Riesgo cambiario", "variación del tipo de cambio", "simular escenarios y decidir cobertura"),
            ("Exclusividad y territorio", "alcance de la representación", "pactar con mínimos de actividad"),
            ("Cumplimiento aduanero", "requisitos y tributos del país", "contrastar con fuente oficial y especialista"),
        ],
        actividad=dict(
            consigna="Ruta Andina evalúa distribuir un lector de códigos fabricado en el exterior. Precio FOB USD 800 por unidad, flete y seguro USD 60, gastos de internación USD 40 y gravámenes asumidos en cero para el ejercicio. Tipo de cambio sintético CLP 950 por USD. Precio de venta local CLP 1.150.000. La comisión pactada con el fabricante, si se actúa como representante, es de 5 % del FOB. Calcula el margen como distribuidor y como representante, y el efecto de un tipo de cambio de CLP 1.000.",
            pasos=["calcular el costo desembarcado en USD y CLP", "calcular el margen como distribuidor", "calcular la comisión como representante", "repetir con el otro tipo de cambio y comparar el riesgo"],
            solucion="Costo desembarcado: 800 + 60 + 40 = USD 900, es decir CLP 855.000 a 950. Margen como distribuidor: 1.150.000 − 855.000 = CLP 295.000 (25,7 %). Con tipo de cambio 1.000 el costo sube a CLP 900.000 y el margen baja a CLP 250.000 (21,7 %), una pérdida de CLP 45.000 por unidad. Como representante la comisión es 5 % × USD 800 = USD 40, es decir CLP 38.000 a 950, sin inventario ni riesgo cambiario sobre el producto. El distribuidor gana más por unidad pero asume cambio, inventario y crédito; el representante gana menos y casi no arriesga. La decisión depende de la capacidad de capital y de la tolerancia al riesgo, y debe repetirse con gravámenes reales.",
            evidencia="tabla de costo desembarcado, comparación de márgenes con dos tipos de cambio y recomendación con condiciones",
            rubrica="30 % cálculo; 30 % lectura del riesgo; 25 % elección del rol; 15 % verificación con fuente oficial",
        ),
        metricas=[metrica("margen sobre costo desembarcado", "precio de venta menos costo desembarcado", "precio de venta", "por embarque y trimestre", "facturas, documentos de internación y contabilidad", "Comercio exterior", "mide rentabilidad real de la línea importada", "no incluye el costo de capital inmovilizado ni el efecto de coberturas")],
        ia=ia("organizar la lista de requisitos y simular escenarios de tipo de cambio", "tarifas públicas, costos sintéticos y términos del Incoterm", "Con estos costos y estos tres tipos de cambio calcula el margen por unidad. Lista los requisitos que debo verificar en fuente oficial. No afirmes aranceles ni requisitos como definitivos.", "tabla de escenarios y lista de verificaciones", "un especialista de comercio exterior valida cada requisito en la fuente oficial", "requisitos desactualizados y cifras no verificadas", "cálculo en hoja y consulta con agente de aduanas"),
        transferencias=["representación de fabricante extranjero", "distribución de insumos importados", "agente de compras en origen", "exportación de servicios con socio local"],
        referencias=["22.01", "22.07", "10.12", "07.04"],
    )],
    "16.07": [dict(
        eje="AB", titulo="Forecast y comisiones por intermediario: calibración y provisión",
        conceptos=[
            ("forecast ponderado", "suma de montos de oportunidades multiplicados por su probabilidad de cierre"),
            ("calibración", "ajuste de las probabilidades declaradas según la tasa de cierre histórica observada"),
            ("provisión de comisión", "estimación de la comisión que se devengará por las ventas previstas"),
            ("sesgo de optimismo", "tendencia sistemática a declarar probabilidades superiores a las que luego se cumplen"),
        ],
        teoria=[
            "La clase 07 construye el forecast del pipeline; esta ampliación agrega una dimensión: cuando parte del pipeline pertenece a intermediarios que cobran comisión, el forecast debe traducirse en provisión de pagos. Cada agente o socio declara oportunidades con una probabilidad, y esas probabilidades suelen estar sesgadas hacia el optimismo. Calibrar con la tasa histórica de cierre de cada intermediario corrige el sesgo y evita pagar de más o presupuestar mal.",
            "La provisión de comisión se calcula sobre la venta esperada, neta de reversión histórica. Esto permite a Finanzas reservar el costo y al área comercial ver el margen esperado por canal. Un forecast sin su costo de venta asociado muestra ingresos, no rentabilidad. Los datos de cada intermediario deben tratarse conforme a la protección de datos personales y a los acuerdos de confidencialidad.",
            "La especialización de intermediación desarrolla el CRM de intermediación con campos para origen, comisión pactada, estado y reversión. Aquí se aplica el método mínimo: declarar, calibrar, ponderar, provisionar y revisar. Las prácticas de Revenue Operations y la gobernanza de datos se tratan en la parte 17 y en commerce-operating-system.",
        ],
        marco=[
            ("Probabilidad declarada", "estimación del intermediario", "contrastar con historial de cierre"),
            ("Calibración", "ajuste por tasa histórica", "recalcular cada trimestre"),
            ("Provisión de comisión", "costo esperado de la venta prevista", "reservar neto de reversión histórica"),
            ("Concentración", "dependencia de pocos intermediarios", "monitorear participación y riesgo"),
            ("Revisión", "comparación entre previsto y real", "registrar el error y ajustar el método"),
        ],
        actividad=dict(
            consigna="El agente A declara 10 oportunidades de CLP 2.000.000 con probabilidad de 30 %; el socio B declara 6 de CLP 3.000.000 con 20 %. La comisión es de 8 % para ambos. El historial muestra que A cerró 22 % y B 20 % en los últimos trimestres. Calcula el forecast declarado, el calibrado y la provisión de comisión.",
            pasos=["calcular el forecast ponderado declarado", "calibrar con la tasa histórica", "calcular la provisión de comisión", "registrar el error y definir la revisión"],
            solucion="Forecast declarado: A = 10 × 2.000.000 × 30 % = CLP 6.000.000; B = 6 × 3.000.000 × 20 % = CLP 3.600.000; total CLP 9.600.000. Calibrado: A = 20.000.000 × 22 % = CLP 4.400.000; B = 18.000.000 × 20 % = CLP 3.600.000; total CLP 8.000.000. Provisión de comisión al 8 %: A = CLP 352.000; B = CLP 288.000; total CLP 640.000, frente a 768.000 con el forecast declarado. El sesgo de A es de 8 puntos porcentuales y debe revisarse; B declara una probabilidad coherente con su historial. El forecast calibrado es el que se usa para planificar caja.",
            evidencia="tabla de forecast declarado y calibrado, provisión de comisión y registro de error",
            rubrica="30 % cálculo; 25 % calibración; 25 % provisión; 20 % revisión y gobernanza",
        ),
        metricas=[metrica("error de forecast por intermediario", "valor absoluto de la diferencia entre venta prevista y real", "venta prevista", "trimestral", "CRM y cierre contable", "Revenue Operations", "mide la confiabilidad de cada intermediario al declarar", "no distingue error de estimación de cambios de mercado")],
        ia=ia("calibrar probabilidades con el historial y detectar sesgos de declaración", "historial anonimizado de oportunidades declaradas y cerradas por intermediario", "Con este historial calcula la tasa de cierre por intermediario y compara con la probabilidad declarada. No proyectes cifras fuera del historial.", "tabla de calibración y sesgos", "Revenue Operations contrasta con el CRM y recalcula una muestra", "extrapolación de pocos datos y sesgo de selección", "cálculo propio en hoja y revisión de pares"),
        transferencias=["forecast con agentes independientes", "pipeline de distribuidores", "programa de referidos", "presupuesto de comisiones"],
        referencias=["16.01", "16.06", "23.08", "23.05"],
    )],
    "24.12": [dict(
        eje="AC", titulo="Venta de productos financieros: comunicación clara y límites con la asesoría",
        conceptos=[
            ("comunicación clara de costos", "presentación de precio, tasas, cargos, seguros y costo total en términos que el cliente pueda comparar"),
            ("técnica de venta", "método para entender necesidades y presentar una oferta; no equivale a recomendación personalizada autorizada"),
            ("asesoría autorizada", "recomendación personalizada sobre inversión o seguros que exige habilitación y deberes específicos conforme a la regulación"),
            ("conflicto de interés", "situación en que el incentivo de quien vende puede influir en lo que recomienda"),
        ],
        teoria=[
            "La clase 12 revisa el cumplimiento normativo del Capstone; esta ampliación aplica ese criterio a un caso sensible: la venta de productos bancarios, de seguros, de pagos e inversión. Una técnica de venta ordena la conversación, identifica necesidades y presenta la oferta; la asesoría autorizada es otra cosa, porque implica una recomendación personalizada con deberes y habilitación específicos. La frontera depende del producto, del país y de la regulación vigente, y debe contrastarse con el texto oficial y con un especialista antes de operar.",
            "La comunicación clara exige mostrar precio y costo total, condiciones, plazos, restricciones, riesgos y consecuencias del incumplimiento, y dejar constancia de lo informado. Sobre el crédito, por ejemplo, el cliente debe poder ver la cuota, el número de cuotas, los seguros asociados y el total que pagará. Las normas de protección al consumidor, de fraudes con tarjetas, de corredores de seguros, del mercado de valores y de servicios financieros tecnológicos fijan reglas que se estudian en integral-legal-studies-program; la teoría de productos financieros corresponde a finance-and-banking-evolution-program.",
            "Lo que no se enseña es presión indebida, ocultamiento de comisiones, venta de productos sin ajuste a la necesidad ni uso de incentivos que contradicen el interés del cliente. La especialización de intermediación dedica las clases 10 y 11 a la comunicación clara y a la venta consultiva financiera, y el laboratorio de rechazo responsable de una venta enseña cuándo no vender. El principio operativo es simple: si el producto no calza con la necesidad declarada, se dice y se renuncia a la venta.",
        ],
        marco=[
            ("Qué se informa", "costo total, condiciones, plazos, restricciones y riesgos", "mostrar en lenguaje simple y dejar constancia"),
            ("Qué no se hace", "presionar, ocultar comisiones o recomendar fuera de habilitación", "prohibir por política y supervisar"),
            ("Frontera con asesoría", "recomendación personalizada autorizada", "derivar cuando exceda el rol o la habilitación"),
            ("Incentivos", "comisión y metas del vendedor", "alinear con el interés del cliente y divulgar cuando corresponda"),
            ("Datos del cliente", "información personal y financiera", "minimizar, proteger y usar sólo para el fin informado"),
        ],
        actividad=dict(
            consigna="Un ejecutivo de una entidad ficticia ofrece a un cliente un crédito de consumo de CLP 3.000.000 a 24 cuotas de CLP 160.000, con un seguro de desgravamen de CLP 4.500 mensuales. El ejecutivo recibe una comisión interna de 1,5 % del monto. Redacta la comunicación de costo y decide qué debe informar y qué no puede hacer.",
            pasos=["calcular el total pagado y el costo del crédito", "sumar el seguro y expresar el costo total", "decidir qué se informa y qué se deriva", "revisar el incentivo del vendedor"],
            solucion="Total de cuotas: 24 × 160.000 = CLP 3.840.000; costo del crédito frente al capital: 840.000. Seguro: 24 × 4.500 = CLP 108.000; costo total con seguro: 948.000, es decir 31,6 % del capital en dos años. Debe informarse cuota, número de cuotas, seguro, total a pagar, posibles cargos y consecuencias de la mora, y verificar que el cliente pueda sostener la cuota. No se puede ocultar el seguro ni presentarlo como obligatorio si no lo es, ni presionar con plazos inventados. La comisión de 1,5 % (CLP 45.000) genera conflicto si empuja a vender más crédito del necesario; la política debe exigir ajuste a la necesidad y revisión de calidad antes de pagar. Las cifras son ilustrativas y no equivalen a una tasa oficial.",
            evidencia="texto de comunicación de costo, checklist de informado, análisis del incentivo y decisión de derivar o rechazar",
            rubrica="30 % cálculo de costo total; 30 % claridad de la comunicación; 25 % límite con asesoría e incentivos; 15 % referencia a fuente vigente",
        ),
        metricas=[metrica("ventas financieras con constancia de información de costos", "ventas con ficha de costos y condiciones entregada y registrada", "ventas financieras cerradas", "mensual", "CRM y registro de ventas", "Cumplimiento comercial", "controla que la información clave se entregue antes del cierre", "no garantiza que el cliente la haya comprendido ni mide reclamos posteriores")],
        ia=ia("revisar guiones de venta financiera y detectar frases de presión o omisión", "guiones anonimizados y política interna, sin datos de clientes", "Revisa este guion e identifica frases que presionen, que omitan costos o que se parezcan a una recomendación personalizada. No des opinión legal; lista qué debe revisar Cumplimiento.", "lista de frases y observaciones", "Cumplimiento y Legal revisan cada observación contra la norma vigente", "falsa seguridad normativa y pasar por alto riesgos propios del producto", "revisión de guiones con checklist de comunicación clara"),
        transferencias=["crédito de consumo", "seguros", "tarjetas y servicios de pago", "productos de inversión y fintech"],
        referencias=["23.12", "11.02", "10.09", "09.01"],
    )],
}


for _lista in AMPLIACIONES_INTERMEDIACION.values():
    for _a in _lista:
        _a["especializacion"] = (
            "Intermediación comercial, representación, distribución y venta especializada", ESPECIALIZACION)
