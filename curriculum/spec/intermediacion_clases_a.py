# -*- coding: utf-8 -*-
"""Clases 01–03 de la especialización de intermediación comercial, representación y venta especializada."""

CLASES_A = [
    dict(
        n="01", slug="mapa-de-profesiones-comerciales-de-intermediacion",
        titulo="Mapa de profesiones comerciales de intermediación",
        nivel="1 · Fundamentos", anfitriona="23.02", lab="01",
        pregunta="¿Qué hace realmente cada profesional comercial, bajo qué contrato trabaja, cómo se le paga y qué riesgo carga, para elegir una ruta con los ojos abiertos?",
        tesis="Los nombres de los oficios comerciales se usan con ligereza: agente, representante, comisionista, intermediario y distribuidor aparecen como sinónimos en avisos de empleo y en conversaciones, pero describen relaciones jurídicas, riesgos económicos y rutas de carrera muy distintas. Esta clase construye un mapa de veinte profesiones con cuatro ejes: a nombre de quién se actúa, quién asume el riesgo de inventario, de crédito y de ingreso, cómo se remunera y si la actividad está regulada. El mapa sirve para elegir una ruta, para leer un contrato antes de firmarlo y para no prometer una función que la ley o el contrato no permiten. Todos los datos de Ruta Andina SpA son sintéticos.",
        resultados=[
            "describir las veinte profesiones comerciales del mapa con sus responsabilidades, modalidad contractual y remuneración típica",
            "clasificar cualquier cargo comercial según cuatro ejes: quién actúa, quién asume el riesgo, cómo se paga y si está regulado",
            "calcular el ingreso neto de un agente independiente a partir de comisión, devoluciones, incobrables y gastos propios",
            "comparar un ingreso por comisión con un ingreso fijo más variable mediante un punto de equilibrio",
            "elegir una ruta profesional fundada en el perfil de riesgo propio y no en el título atractivo del cargo",
        ],
        def_simple="Un profesional comercial de intermediación ayuda a que un producto o servicio ajeno llegue a un comprador, y cobra por ello; lo que cambia de un oficio a otro es a nombre de quién actúa y quién pierde si la venta sale mal.",
        def_formal="Un profesional comercial de intermediación es la persona natural o jurídica que, sin ser dueña final del bien o servicio, o siéndolo sólo transitoriamente, participa en la captación, promoción, negociación o conclusión de operaciones entre un proveedor y un comprador, a cambio de una retribución (comisión, margen, honorario o salario) definida por contrato. Su posición se caracteriza por cuatro variables: la facultad de obligar a otro, la asunción de riesgos de inventario y de crédito, la forma de retribución y el grado de regulación sectorial aplicable.",
        conceptos=[
            ("principal", "persona o empresa por cuenta de la cual se actúa y que, por lo general, es titular del producto, del precio y de la responsabilidad frente al comprador"),
            ("agente", "intermediario independiente y estable que promueve o concluye operaciones por cuenta del principal a cambio de comisión, sin ser su empleado"),
            ("comisionista", "quien contrata en nombre propio pero por cuenta ajena y responde frente al tercero con quien contrata"),
            ("distribuidor", "quien compra para revender, asume inventario y crédito y gana el margen entre compra y venta"),
            ("margen de intermediación", "diferencia entre el precio al que se compra y el precio al que se vende, de la que se pagan los costos propios"),
            ("comisión", "porcentaje o monto pagado por operación concluida, cobrada o renovada, según lo pactado"),
            ("riesgo de ingreso", "probabilidad de que el ingreso del periodo sea menor al esperado por ventas bajas, reversiones o clientes que no pagan"),
            ("cuenta clave", "cliente cuyo volumen o importancia estratégica justifica un responsable dedicado y un plan propio"),
            ("actividad regulada", "actividad comercial que exige autorización, registro o supervisión específica, como la de ciertos productos de seguro, valores o crédito"),
        ],
        fundamentos=[
            "Un mapa de profesiones sirve para dejar de discutir nombres y empezar a discutir condiciones. En la práctica, un aviso que busca «representante comercial» puede ofrecer un empleo con sueldo base, un contrato de agencia a comisión pura o una reventa disfrazada, y el candidato que no distingue las tres firma lo que no entiende. Por eso la clase propone cuatro ejes que aplican a cualquier cargo: a nombre de quién actúa quien vende (propio, del principal o de ambos), quién asume el riesgo de inventario y de crédito, cómo se retribuye (salario, comisión, margen, honorario, éxito) y si existe una autorización o supervisión sectorial. Con esos cuatro datos se puede ubicar cualquier cargo en el mapa y prever sus riesgos.",
            "El primer grupo reúne a los intermediarios independientes que cobran comisión: el agente comercial, el representante comercial, el comisionista, el intermediario comercial en sentido amplio, el agente de ventas independiente y el representante de fabricantes. Comparten rasgos: no son empleados, ofrecen sus propios medios, mantienen una cartera y suelen cobrar un porcentaje sobre ventas netas cobradas. Se diferencian en el grado de facultad: el agente promueve y a veces concluye; el representante suele actuar con exclusividad territorial para una o varias líneas; el comisionista contrata en su propio nombre por cuenta ajena y responde frente al tercero; el representante de fabricantes atiende varias marcas complementarias en un territorio. Cada uno exige leer el contrato antes que el título.",
            "El segundo grupo compra para revender. El distribuidor y el mayorista adquieren mercadería, la almacenan, la financian a sus clientes y ganan un margen. No cobran comisión: ganan por la diferencia de precio, pero también pierden si el inventario no rota o si el cliente no paga. Su ventaja frente al agente es el control del precio de reventa y de la relación con el comprador final; su desventaja, el capital inmovilizado. El mayorista trabaja con volumen y bajo margen unitario, y suele abastecer a minoristas y distribuidores menores. Esta decisión de comprar o no comprar el producto es la que cambia el riesgo económico más que cualquier otra.",
            "El tercer grupo opera sobre la cadena de abastecimiento y el comercio exterior. El corredor de productos acerca oferentes y demandantes de bienes, a menudo sin tomar posesión, y cobra una comisión pagada por una o ambas partes. El agente de compras actúa por cuenta del comprador: busca proveedores, compara ofertas, negocia y coordina la entrega, y su incentivo debe declararse porque cobrar también al proveedor genera un conflicto. El agente de comercio internacional ayuda a exportar o importar: identifica mercados, interpreta requisitos de aduana y de documentos y coordina con transportistas y bancos. Su valor está en conocer reglas ajenas al comprador local, y su riesgo es que un error documental recae sobre quien le encargó la operación.",
            "El cuarto grupo son los roles corporativos de ventas: el ejecutivo comercial, el Account Executive, el Key Account Manager y el Business Development Manager. Son empleados, con sueldo y variable, y su diferencia está en el momento y el objeto. El Account Executive cierra oportunidades calificadas por otros; el Key Account Manager gestiona y desarrolla pocos clientes grandes con un plan de cuenta; el Business Development Manager abre mercados, canales o alianzas nuevas; el ejecutivo comercial es el rol genérico que combina prospección, propuesta y cierre en organizaciones pequeñas. La literatura sobre especialización de equipos comerciales muestra que separar generación, cierre y gestión eleva la productividad cuando el volumen lo justifica. Como son empleados, su relación se rige por el derecho del trabajo ({n:codigo-trabajo}).",
            "El quinto grupo reúne dos figuras de conocimiento y relación: el consultor comercial y el especialista en alianzas. El consultor vende criterio: diagnostica el proceso comercial de otra empresa, diseña su sistema y cobra honorarios por proyecto o retainer, no por venta. Su riesgo es el de cualquier prestador de servicios profesionales: entrega lo pactado aunque el cliente no logre resultados, salvo que haya pactado éxito. El especialista en alianzas construye acuerdos con socios que venden, integran o recomiendan el producto de la empresa, y mide ingresos influenciados, calidad del socio y costo de gestión. Es la profesión que más depende de la confianza entre organizaciones y de la claridad de las reglas de reparto.",
            "El sexto grupo, el de productos financieros, merece una advertencia propia. El ejecutivo de productos bancarios, el comercializador de seguros y el especialista en distribución de productos financieros venden contratos cuyo costo, riesgo y condiciones afectan el patrimonio del cliente. Por eso operan en un marco regulado: la intermediación de seguros, la oferta de valores o el crédito tienen supervisores, requisitos de registro y deberes de información que mandan sobre cualquier material de formación. Esta especialización enseña técnicas de comunicación y de proceso comercial, no sustituye la asesoría financiera ni el derecho vigente, y deriva la teoría al programa de finanzas. Quien no cumple el requisito de autorización no puede ejercer, por mucho que domine la técnica.",
            "La remuneración es la forma más honesta de ver el riesgo. El empleado tiene ingreso fijo y asume poco riesgo; el agente independiente tiene ingreso variable y paga sus propios gastos, seguros e impuestos; el distribuidor pone capital y gana por margen; el consultor cobra por proyecto y asume el riesgo de la demanda de su tiempo. Mientras más transferido está el riesgo al profesional, mayor debe ser el potencial de ganancia, la autonomía y la protección contractual. Un esquema de comisión pura sin exclusividad, sin cartera protegida y sin indemnización traslada todo el riesgo y ofrece poca compensación; el ejercicio central del laboratorio es calcular exactamente cuánto queda después de gastos.",
            "Las competencias son comunes en un núcleo y específicas en la periferia. El núcleo incluye investigar el mercado, calificar oportunidades, diagnosticar con preguntas, proponer con claridad, negociar con intereses, registrar en un sistema y cumplir lo prometido. La periferia cambia: el distribuidor necesita gestión de inventario y crédito; el agente internacional, conocimiento aduanero y de Incoterms; el KAM, planificación de cuentas y mapa de influencias; el comercializador de seguros, conocimiento del producto y de los deberes de información; el especialista en alianzas, diseño de acuerdos y gobierno de socios. Las herramientas siguen el mismo patrón: CRM y propuestas para todos, y un conjunto sectorial para cada ruta.",
            "Elegir una ruta es una decisión de perfil de riesgo y de etapa de carrera, no de prestigio. Quien necesita ingreso estable y aprender del oficio hará bien en empezar como ejecutivo con sueldo; quien tiene cartera y reputación puede pasar a agente y capturar más margen; quien tiene capital y capacidad logística puede ser distribuidor; quien acumula criterio puede ser consultor. Ninguna ruta es mejor en abstracto: cada una cambia el dinero que se gana por el riesgo que se corre. La regla de oro es pedir por escrito las condiciones, calcular el ingreso neto con supuestos conservadores y rechazar lo que no pueda explicarse con claridad.",
        ],
        distinciones=[
            ("Agente no es empleado", "el agente es independiente, usa sus propios medios y cobra comisión; el empleado tiene subordinación, horario y sueldo según el derecho laboral"),
            ("Comisionista no es agente", "el comisionista contrata en su propio nombre por cuenta ajena y responde ante el tercero; el agente promueve o concluye por cuenta del principal"),
            ("Distribuidor no es representante", "el distribuidor compra y revende asumiendo riesgo de inventario y crédito; el representante no toma el producto como propio"),
            ("Corredor no es asesor", "el corredor acerca partes y cobra por la operación; el asesor responde por el consejo y debe cumplir deberes propios, que en materia financiera están regulados"),
            ("Consultor no es vendedor", "el consultor cobra por criterio y proyecto; el vendedor cobra por resultado comercial"),
            ("Ejecutivo bancario no es asesor financiero autorizado", "vende productos de su institución con deberes de información; no reemplaza la asesoría autorizada ni la teoría financiera"),
        ],
        metodo=[
            "identificar al principal, al comprador y a quien firmará el contrato",
            "preguntar si quien vende puede obligar al principal o sólo promover",
            "preguntar quién compra la mercadería y quién asume el riesgo de crédito",
            "reconstruir la remuneración en una fórmula con base, tasa, devoluciones e incobrables",
            "restar gastos propios, impuestos y tiempo no pagado para obtener un ingreso neto",
            "verificar si la actividad requiere autorización, registro o supervisión",
            "comparar al menos dos rutas con el mismo perfil de riesgo y decidir con el punto de equilibrio",
        ],
        matriz_intro="La tabla comparada resume las veinte profesiones. Las remuneraciones y modalidades son típicas y variables; la regla es siempre el contrato firmado y la norma vigente.",
        matriz=[
            ("Agente comercial", "promueve y a veces concluye ventas por cuenta de un principal, con cartera propia", "contrato de agencia o prestación de servicios; comisión sobre ventas netas cobradas", "CRM, listas de precios, contrato, informe de visitas"),
            ("Representante comercial", "representa una o varias líneas en un territorio, a menudo con exclusividad", "contrato de representación; comisión escalonada y a veces mínimo mensual", "agenda de visitas, catálogo, reporte de territorio"),
            ("Comisionista", "contrata en su nombre por cuenta ajena y responde frente al tercero", "comisión mercantil; porcentaje por operación y reembolso de gastos", "documentos de operación, rendición de cuentas"),
            ("Intermediario comercial", "acerca oferta y demanda sin tomar posesión; término amplio", "comisión por operación o honorario fijo", "base de contactos, propuestas, contrato de intermediación"),
            ("Distribuidor", "compra, almacena, revende y financia a sus clientes", "margen entre compra y venta; descuento por volumen", "inventario, crédito, logística, ERP"),
            ("Mayorista", "vende en grandes volúmenes a minoristas y distribuidores menores", "margen unitario bajo y alto volumen; descuentos por pronto pago", "almacén, rotación, listas por escala"),
            ("Corredor de productos", "conecta compradores y vendedores de bienes, sin tomar posesión", "comisión pagada por una o ambas partes", "red de contactos, muestras, contratos tipo"),
            ("Agente de compras", "actúa por cuenta del comprador: busca, compara y negocia proveedores", "honorario o porcentaje sobre compras, declarado", "matriz de proveedores, auditoría, órdenes de compra"),
            ("Ejecutivo comercial", "prospecta, propone y cierra en organizaciones pequeñas", "empleo: sueldo base más variable", "CRM, propuesta, forecast"),
            ("Account Executive", "cierra oportunidades calificadas en un ciclo definido", "empleo: base más variable sobre cuota", "CRM, demostración, propuesta, negociación"),
            ("Key Account Manager", "gestiona pocas cuentas grandes con plan estratégico", "empleo: base más bono por retención y expansión", "plan de cuenta, mapa de influencias, revisión de negocio"),
            ("Business Development Manager", "abre mercados, canales y alianzas nuevas", "empleo: base más variable por hitos y por ingresos nuevos", "análisis de mercado, acuerdos, tablero de pipeline"),
            ("Representante de fabricantes", "atiende varias marcas complementarias en un territorio", "comisión por línea y exclusividad por marca", "portafolio, catálogos, visitas a distribuidores"),
            ("Agente de comercio internacional", "ayuda a exportar o importar: mercados, documentos y coordinación", "comisión o retainer más éxito", "Incoterms, documentos, aduana, transportistas"),
            ("Consultor comercial", "diagnostica y diseña el sistema comercial de otra empresa", "honorarios por proyecto o retainer", "diagnóstico, playbooks, tableros"),
            ("Agente de ventas independiente", "vende por cuenta propia para varios principales sin exclusividad", "comisión pura, sin sueldo ni protección", "CRM propio, agenda, contabilidad"),
            ("Ejecutivo de productos bancarios", "ofrece cuentas, créditos y tarjetas de su institución con deberes de información", "empleo: base más variable sujeto a política de conducta", "ficha de producto, simulador, registro de consentimientos"),
            ("Comercializador de seguros", "intermedia pólizas bajo el régimen de intermediarios de seguros", "comisión de la aseguradora; régimen regulado y registro", "ficha de póliza, cotizadores, registro"),
            ("Especialista en distribución de productos financieros", "diseña y gestiona canales que distribuyen productos de terceros", "salario más variable por canal, bajo conducta regulada", "acuerdos de canal, formación del socio, monitoreo"),
            ("Especialista en alianzas y partnerships", "diseña, firma y gestiona socios que venden, integran o recomiendan", "empleo: base más bono por ingreso influenciado", "contrato de socio, portal, tablero de socios"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA (datos sintéticos) trabaja con un agente independiente que representa a un fabricante de repuestos en la zona sur. El contrato fija 6 % sobre ventas netas cobradas. En el trimestre, las ventas facturadas del agente fueron de $90.000.000, hubo devoluciones por $4.500.000 y $10.000.000 aún no se cobran. Los gastos propios del agente fueron: viajes $900.000, seguro y teléfono $300.000 y contador $450.000.",
            pasos=[
                "Se determina la base de comisión: ventas netas cobradas = 90.000.000 − 4.500.000 − 10.000.000 = $75.500.000.",
                "Se calcula la comisión bruta: 6 % × 75.500.000 = $4.530.000.",
                "Se suman los gastos propios: 900.000 + 300.000 + 450.000 = $1.650.000.",
                "Se obtiene el ingreso neto antes de impuestos: 4.530.000 − 1.650.000 = $2.880.000 por trimestre, es decir $960.000 al mes.",
                "Se advierte que los $10.000.000 no cobrados no generan comisión hoy; si se cobran el próximo trimestre, el agente devengará 6 % × 10.000.000 = $600.000 adicionales, siempre que el contrato lo permita.",
                "Se calcula la comisión como porcentaje del facturado: 4.530.000 / 90.000.000 = 5,03 %, no el 6 % nominal. La diferencia es el costo del riesgo de devolución y de crédito que carga el agente.",
                "Se compara con la expectativa inicial del agente de $1.800.000 mensuales (6 % × 90.000.000 = 5.400.000 por trimestre, sin gastos): el ingreso real de $960.000 es 53,3 % de lo esperado.",
            ],
            resultado="El ingreso neto del agente es de $2.880.000 por trimestre. El 6 % nominal equivale a 5,03 % del facturado y 3,2 % neto de gastos. Lo importante para elegir la ruta no es la tasa de comisión, sino la base sobre la que se aplica y los gastos que se descuentan.",
        ),
        ejemplo2=dict(
            enunciado="Una ejecutiva comercial de Ruta Andina recibe sueldo base de $900.000 al mes más 2 % de las ventas netas cobradas. El agente del ejemplo anterior gana 6 % con gastos propios de $1.650.000 por trimestre. ¿Qué ventas netas cobradas necesita el agente para igualar a la ejecutiva?",
            pasos=[
                "Ingreso trimestral de la ejecutiva con las mismas ventas (75.500.000): base 3 × 900.000 = 2.700.000; variable 2 % × 75.500.000 = 1.510.000; total $4.210.000.",
                "Ingreso neto del agente con esa base: $2.880.000, es decir $1.330.000 menos que la ejecutiva.",
                "Punto de equilibrio: 0,06 × B − 1.650.000 = 4.210.000, de donde B = 5.860.000 / 0,06 = $97.666.667.",
                "El agente debe cobrar $97,67 millones netos por trimestre, 29,4 % más que el volumen del ejemplo, para igualar a la ejecutiva.",
                "A partir de ese punto cada $1.000.000 adicionales de base le aportan $60.000 al agente y $20.000 a la ejecutiva: el agente gana más sólo si el volumen crece.",
                "Se agrega un factor no monetario: la ejecutiva tiene seguro de cesantía, vacaciones y herramientas pagadas; el agente no. Se revisa si el excedente de ingreso compensa esa diferencia.",
            ],
            resultado="El agente supera a la ejecutiva sólo por encima de $97,67 millones de ventas netas cobradas por trimestre. Elegir la ruta de agente tiene sentido si ese volumen es realista con cartera propia; si no lo es, la comisión pura es la peor opción.",
        ),
        codigo=dict(
            titulo="Calculadora de ingreso neto de un agente y punto de equilibrio",
            lenguaje="python",
            fuente="""def ingreso_agente(ventas, devoluciones, incobrables, tasa, gastos):
    base = ventas - devoluciones - incobrables
    comision = round(base * tasa)
    return base, comision, comision - gastos


def equilibrio(tasa, gastos, ingreso_objetivo):
    # ventas netas cobradas necesarias para igualar un ingreso objetivo
    return round((ingreso_objetivo + gastos) / tasa)


def fmt(x):
    return f"{x:,}".replace(",", ".")


gastos = 900_000 + 300_000 + 450_000
base, comision, neto = ingreso_agente(
    90_000_000, 4_500_000, 10_000_000, 0.06, gastos
)
print("Base de comision:", fmt(base))
print("Comision bruta:", fmt(comision))
print("Ingreso neto trimestral:", fmt(neto))
print("Como % del facturado:", round(comision / 90_000_000 * 100, 2))

ejecutiva = 3 * 900_000 + round(0.02 * base)
print("Ingreso ejecutiva:", fmt(ejecutiva))
print("Equilibrio del agente:", fmt(equilibrio(0.06, gastos, ejecutiva)))
""",
            explicacion="El programa reproduce los dos ejemplos de la clase. Cambia la tasa, los gastos o las devoluciones y observa cómo se mueve el punto de equilibrio: la herramienta enseña que el riesgo de ingreso depende de la base y de los gastos, no sólo del porcentaje.",
        ),
        glosario=[
            ("agente comercial", "commercial agent", "intermediario independiente que promueve o concluye operaciones por cuenta de un principal a cambio de comisión"),
            ("principal", "principal", "persona por cuenta de la cual actúa el intermediario"),
            ("comisionista", "commission agent", "quien contrata en nombre propio por cuenta ajena"),
            ("distribuidor", "distributor", "quien compra para revender y asume inventario y crédito"),
            ("mayorista", "wholesaler", "distribuidor que vende en volumen a minoristas u otros distribuidores"),
            ("ejecutivo de cuentas clave", "key account manager", "responsable de pocas cuentas grandes con plan estratégico"),
            ("desarrollo de negocios", "business development", "función que abre mercados, canales y alianzas nuevas"),
            ("ingreso neto", "net income", "comisión o margen menos gastos propios, antes de impuestos"),
            ("punto de equilibrio", "break-even point", "volumen en que dos esquemas de ingreso se igualan"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "régimen jurídico de la agencia, del mandato y de la relación laboral; este curso sólo los usa como restricción de diseño"),
            ("finance-and-banking-evolution-program", "teoría financiera de los productos que venden las rutas bancarias y de seguros"),
            ("modern-business-creation-program", "creación y financiamiento de la empresa si la ruta elegida es distribuidor o agencia propia"),
        ],
        casos=[
            ("básico", "Un candidato recibe una oferta de «ejecutivo comercial independiente» sin sueldo, con 4 % de comisión sobre ventas facturadas y gastos de viaje a su cargo. No hay exclusividad ni cartera protegida.", "Es un agente de ventas independiente con ingreso de alto riesgo, no un ejecutivo. Se calcula el ingreso neto con supuestos conservadores y se pide por escrito el contrato, la base de comisión y qué ocurre con las devoluciones antes de aceptar."),
            ("intermedio", "Ruta Andina debe decidir si captar un nuevo territorio con un distribuidor que compra y revende o con un agente a comisión. El distribuidor pide 25 % de margen y financiar el inventario; el agente pide 8 % y que el fabricante despache.", "Se compara el costo total: el distribuidor ahorra gestión al fabricante pero desplaza el control de precio y de cliente; el agente conserva control y asume menos capital propio. La decisión depende de si la empresa quiere controlar la relación con el cliente o transferir riesgo."),
            ("avanzado", "Una persona quiere dedicarse a vender seguros y créditos de consumo a comisión, con una lista de contactos y sin autorización. Un tercero le ofrece un «paquete de capacitación» y la posibilidad de «empezar de inmediato».", "No puede ejercer sin la autorización y el registro que exige la regulación; vender sin cumplirlos expone a sanciones y a perjuicio al cliente. Se rechaza el atajo, se verifica el requisito en la norma vigente y se orienta la formación al programa de finanzas. La técnica comercial es necesaria pero nunca reemplaza la autorización."),
        ],
        riesgos=[
            ("Jurídico", "Presentar a un agente como empleado o a un empleado como agente altera derechos y obligaciones; la relación laboral se rige por el derecho del trabajo ({n:codigo-trabajo}) y la actividad de productos financieros por su regulación sectorial."),
            ("Ético", "Ocultar al cliente que el intermediario cobra comisión de la contraparte, o prometer un ingreso que el contrato no sostiene, convierte la orientación en engaño."),
            ("Comercial", "Elegir ruta por el título o por la tasa nominal de comisión, sin calcular el ingreso neto, produce ingresos sistemáticamente menores a los esperados."),
            ("Reputacional", "Un intermediario que vende sin autorización o sin explicar condiciones daña a su principal; la reputación del canal es la del que representa."),
        ],
        ejercicios=[
            "Clasifica los veinte oficios del mapa según los cuatro ejes: a nombre de quién actúa, quién asume el riesgo, cómo se paga y si está regulado.",
            "Calcula el ingreso neto de un agente con 8 % de comisión, ventas facturadas de $60.000.000, devoluciones de $2.000.000, incobrables de $3.000.000 y gastos de $1.200.000.",
            "Calcula el punto de equilibrio entre un agente con 7 % y gastos de $1.500.000 por trimestre frente a un ejecutivo con ingreso fijo de $3.600.000 por trimestre.",
            "Escribe una lista de preguntas para exigir por escrito antes de aceptar un contrato de agente: base de comisión, territorio, exclusividad, devoluciones, terminación.",
            "Redacta un párrafo que explique a un comprador la diferencia entre un distribuidor y un representante, sin usar jerga.",
            "Elige una ruta profesional para tu perfil de riesgo y justifica con un cálculo de ingreso neto bajo un supuesto de ventas conservador.",
        ],
        errores=[
            ("Confundir el título con la relación", "Lee el contrato y aplica los cuatro ejes antes de aceptar un cargo."),
            ("Calcular la comisión sobre el facturado", "La base real es la venta neta cobrada: se restan devoluciones e incobrables."),
            ("Ignorar los gastos propios del agente", "Se descuentan viajes, seguros, contabilidad e impuestos antes de comparar."),
            ("Comparar tasas sin comparar bases", "Un 8 % sobre una base reducida puede rendir menos que un 6 % sobre la base completa."),
            ("Suponer que la técnica reemplaza la autorización", "En seguros, valores y crédito, la actividad exige requisitos y registro propios."),
            ("Prometer un ingreso sin respaldo contractual", "Se comunica sólo lo que el contrato sostiene y se declara el riesgo."),
        ],
        rubrica=[
            ("Clasificación de profesiones", "25 %", "ubica cada oficio en los cuatro ejes sin mezclar relaciones"),
            ("Cálculo de ingreso", "30 %", "base, comisión, gastos y neto correctos y con supuestos declarados"),
            ("Comparación de rutas", "25 %", "punto de equilibrio calculado y lectura del riesgo"),
            ("Prudencia regulatoria", "20 %", "identifica actividades reguladas y remite a la norma vigente"),
        ],
        preguntas=[
            "¿Qué cuatro ejes sirven para ubicar cualquier profesión comercial y por qué importa más el contrato que el título?",
            "¿En qué se diferencian un agente comercial, un comisionista y un distribuidor en riesgo y retribución?",
            "¿Por qué el 6 % nominal puede equivaler a 5,03 % del facturado, y qué factores explican la diferencia?",
            "¿Qué mide el punto de equilibrio entre una ejecutiva con sueldo y un agente con comisión y qué decisión orienta?",
            "¿Qué profesiones del mapa exigen autorización o supervisión y qué debe hacer quien aún no la tiene?",
            "¿Cuál es la diferencia entre un Account Executive, un Key Account Manager y un Business Development Manager?",
        ],
        normas=["codigo-trabajo", "ley-19496"],
        refs=[("ross", "especializacion"), ("weinberg-sales", "proceso-nueva-venta"), ("zoltners", "incentivos"), ("coughlan-channels", "flujos-de-canal")],
    ),
    dict(
        n="02", slug="representar-promover-recomendar-negociar-e-intermediar",
        titulo="Representar, promover, recomendar, negociar e intermediar",
        nivel="1 · Fundamentos", anfitriona="24.12", lab="01",
        pregunta="Cuando alguien actúa entre un proveedor y un comprador, ¿qué está haciendo exactamente, con qué facultad y bajo qué autorización?",
        tesis="Seis verbos se usan como si fueran uno solo: representar, promover, recomendar, negociar, intermediar y ejecutar un contrato. Cada uno corresponde a un nivel distinto de facultad, de responsabilidad y de regulación. Quien promueve un producto no obliga a nadie; quien representa puede obligar a su principal; quien recomienda con comisión tiene un interés que debe declarar; quien intermedia una actividad regulada necesita autorización; quien ejecuta un contrato responde por su cumplimiento. Esta clase fija esas diferencias, las cruza con los modelos de mercado (B2B, B2C y B2G, venta directa e indirecta, exclusiva y no exclusiva) y enseña a decidir qué actividad corresponde a cada caso y qué requisito legal o contractual la habilita.",
        resultados=[
            "distinguir representación, promoción, recomendación, negociación, intermediación regulada y ejecución contractual en casos concretos",
            "clasificar una operación según el mercado (B2B, B2C, B2G) y los requisitos propios de cada uno",
            "comparar venta directa, indirecta y por agente con un cálculo de ingreso neto para el principal",
            "decidir cuándo conviene un esquema exclusivo o no exclusivo y qué obligaciones recíprocas implica",
            "detectar cuándo una actividad requiere autorización o supervisión sectorial y abstenerse si no se cumple",
        ],
        def_simple="Actuar entre dos partes puede ser mostrar, aconsejar, discutir condiciones, juntar a las partes o cumplir lo acordado; cada acción tiene una responsabilidad distinta y no todas se pueden hacer sin permiso.",
        def_formal="Se distingue, por la extensión de la facultad y de la responsabilidad, entre representación (facultad de obligar al principal frente a terceros), promoción (difusión de una oferta sin facultad de concluir), recomendación (sugerencia fundada que puede o no estar asociada a un interés económico), negociación (discusión de términos hasta un acuerdo), intermediación regulada (actividad de acercamiento o conclusión sometida a autorización o supervisión sectorial) y ejecución contractual (cumplimiento y exigibilidad de lo pactado). Cada categoría se vincula con deberes de información, con límites de autoridad y con una regla de responsabilidad propia.",
        conceptos=[
            ("facultad de representación", "poder otorgado por el principal para obligarlo frente a terceros dentro de límites definidos"),
            ("promoción", "difusión de una oferta ajena sin facultad de concluir ni negociar condiciones"),
            ("recomendación", "sugerencia a un comprador sobre una opción, que puede venir con interés económico asociado"),
            ("negociación", "discusión estructurada de términos para llegar a un acuerdo entre intereses parcialmente opuestos"),
            ("intermediación regulada", "actividad de acercamiento o conclusión cuya ley o regulador exige autorización, registro o supervisión"),
            ("ejecución contractual", "cumplimiento de las obligaciones pactadas: entrega, facturación, cobro, posventa y garantías"),
            ("mercado B2B", "venta entre empresas, con decisión por comité, contratos negociados y ciclos largos"),
            ("mercado B2C", "venta a consumidores finales, con protección legal reforzada y decisión individual"),
            ("mercado B2G", "venta a organismos del Estado, regida por reglas de compra pública, licitación y transparencia"),
        ],
        fundamentos=[
            "Los seis verbos se separan por la pregunta: ¿puede esta persona obligar a alguien? Quien promueve una oferta (comparte un catálogo, invita a una demostración, difunde una promoción) no obliga al principal; si el comprador acepta, deberá contratar con quien tenga la facultad. Quien representa puede obligar al principal dentro del poder que recibió, y ese límite debe estar escrito: monto máximo, descuento máximo, territorio, productos. La mayor fuente de conflictos entre principales e intermediarios es la facultad ambigua, porque un comprador de buena fe puede creer que quien le habla está autorizado a cerrar. La facultad se verifica en tres planos: el poder escrito que recibió el intermediario, la apariencia que un tercero de buena fe puede razonablemente inferir de su tarjeta y de su correo corporativo, y la ratificación posterior, porque un principal que acepta sin reparos un negocio cerrado fuera de poder suele quedar obligado. Controlar los tres planos evita sorpresas.",
            "Recomendar es distinto de promover. La promoción comunica una oferta; la recomendación evalúa una opción para una necesidad concreta y por eso crea una expectativa de interés del comprador. Cuando quien recomienda cobra una comisión del vendedor, tiene un interés que el comprador debe conocer: si la recomendación parece neutral y no lo es, se vuelve engañosa. Por eso la regla de oro en esta especialización es la divulgación del incentivo antes de recomendar, y la abstención cuando el producto no conviene al cliente aunque pague más comisión. Además rige un criterio de proporcionalidad: a mayor impacto del producto en el patrimonio, la salud o la seguridad del cliente, mayor profundidad exigible al diagnóstico y a la información. Recomendar una marca de herramientas se resuelve con compatibilidad y precio; recomendar un crédito o un seguro exige explicar costos, riesgos y restricciones y reconocer los límites del propio rol.",
            "Negociar es otra función. Un intermediario puede negociar sin tener facultad para concluir (negocia y devuelve al principal), o con facultad limitada (concluye si el precio queda dentro de un rango), o con facultad plena. Cada nivel implica entrenamiento y riesgos distintos. Un representante con facultad limitada debe saber cuándo detenerse y escalar; un comprador sofisticado explorará los límites de esa facultad. La negociación basada en intereses, criterios objetivos y alternativas se aplica en cualquiera de los niveles, pero la responsabilidad por el acuerdo depende de qué facultad tenía quien lo cerró. Conviene también registrar cada concesión: qué se pidió, qué se cedió y por qué, de modo que el principal pueda ratificar o corregir con información completa y el comprador reciba un trato consistente entre una reunión y la siguiente.",
            "Intermediar es acercar partes y, según el caso, participar en la conclusión. En muchos mercados es una actividad libre: nadie necesita licencia para presentar a un fabricante con un distribuidor. En otros, la ley la somete a autorización: la intermediación de seguros, la oferta pública de valores, ciertas formas de crédito y los servicios financieros tecnológicos tienen reguladores y requisitos de registro. La regla práctica es preguntar por el producto, no por el oficio: si lo intermediado es un contrato financiero, de seguro o de valores, hay que verificar primero qué dice la regulación vigente y quién está autorizado a ofrecerlo ({n:ley-21521} es un ejemplo en servicios financieros tecnológicos).",
            "Ejecutar un contrato es una función aparte, y mezclarla con la venta ha originado numerosos conflictos. Entregar, instalar, facturar, cobrar y atender garantías es cumplir lo prometido. Un representante que sólo promueve no responde por los plazos de entrega; uno que además cobra y coordina despachos asume una responsabilidad operativa. El principal debe declarar qué funciones delega y cuáles retiene. El comprador, por su parte, necesita saber a quién reclamar, y la claridad sobre ese punto reduce reclamos y protege al intermediario de responsabilidades que no asumió. La buena práctica es una matriz de responsabilidades por etapa (cotizar, aceptar, entregar, instalar, facturar, cobrar, atender garantías y reclamos) con un responsable nominado por etapa y un criterio de escalamiento cuando el plazo se vence.",
            "El tipo de mercado cambia las reglas. En B2B el contrato se negocia, el comité compra y la comunicación comercial es amplia; la protección del consumidor aplica poco, pero la buena fe, los pactos de confidencialidad y la libre competencia aplican siempre. En B2C la persona natural es consumidora y la ley la protege con deberes de información, publicidad veraz y derechos de retracto o garantía según el caso ({n:ley-19496}); las prácticas de presión y la letra chica son particularmente riesgosas. En B2G el comprador es un organismo público, la compra pasa por procedimientos de licitación, registros, transparencia y reglas de integridad que condicionan quién puede ofrecer y cómo.",
            "La venta directa, la indirecta y por agente son tres caminos con costos y riesgos propios. En la directa, el principal contrata vendedores y controla precio, relación y datos, pero asume costo fijo. En la indirecta, vende a través de distribuidores que compran y revenden: el principal reduce costo y capital, pero cede control del cliente y del precio final. Por agente, paga comisión variable y conserva el control contractual, aunque debe supervisar. Elegir camino no es un acto de fe: se calcula el ingreso neto por operación, el riesgo de crédito y el volumen mínimo donde cada opción se paga, tal como lo muestran los dos ejemplos numéricos de la clase.",
            "La exclusividad es una promesa recíproca. En un esquema exclusivo, el principal se compromete a no designar a otro en el territorio o la cartera, y el intermediario a no vender productos competidores. A cambio, ambos suelen exigir mínimos de venta, informes y cooperación. En un esquema no exclusivo, el principal puede designar a otros y el intermediario puede representar a varios principales. La exclusividad aumenta el compromiso, pero también aumenta la dependencia: si el intermediario no rinde, el territorio queda inmovilizado. Por eso conviene pactar mínimos, causas de pérdida de exclusividad y plazos de revisión. Una práctica útil es limitar la exclusividad a doce meses renovables y condicionar la renovación al cumplimiento de mínimos, a la calidad de la gestión de cuentas y a la ausencia de reclamos graves.",
            "Un último eje es el conflicto de interés, que atraviesa los seis verbos. Un agente de compras que cobra al comprador y al proveedor, un recomendador que gana más con el producto más caro, un intermediario que oculta una comisión: todos distorsionan una decisión ajena. Las prácticas deseables son pocas y claras: declarar la relación y la comisión, evitar incentivos que premien el producto equivocado, abstenerse cuando el cliente no es el destinatario adecuado y documentar la decisión. Las preguntas de ética del programa y la clase 12 profundizan esta regla. Un procedimiento sencillo consiste en cuatro pasos: declarar la relación y el incentivo, ofrecer al menos una alternativa comparable cuando exista, registrar el criterio de la recomendación y permitir que el cliente decida sin plazo artificial. Ese procedimiento transforma un valor abstracto en una rutina verificable y protege a quien lo aplica.",
            "El mercado B2G merece una lectura aparte porque combina oportunidad y riesgo reputacional. Vender al Estado exige conocer procedimientos de compra pública, registros de proveedores, bases de licitación, garantías, plazos y reglas de integridad y probidad. El intermediario que promete influencia en lugar de ofrecer un producto adecuado cruza una frontera ética y legal, y expone a su principal a sanciones y a pérdida de reputación. La práctica profesional consiste en leer las bases, formular ofertas técnicas y económicas completas, cumplir los plazos y abstenerse de cualquier gestión que busque ventajas fuera del procedimiento. Las normas de compra pública y de responsabilidad penal de la persona jurídica se contrastan en su texto vigente y en el programa jurídico hermano.",
        ],
        distinciones=[
            ("Representar no es promover", "quien representa puede obligar al principal; quien promueve sólo difunde una oferta y no puede concluir"),
            ("Recomendar no es asesorar", "recomendar un producto en una venta no equivale a la asesoría autorizada que regulan ciertos sectores"),
            ("Negociar no es concluir", "se puede negociar sin facultad de cerrar; concluir exige poder suficiente"),
            ("Intermediar no es siempre libre", "en seguros, valores y crédito la actividad exige autorización y supervisión"),
            ("Ejecutar no es vender", "cumplir, entregar y cobrar son obligaciones posteriores a la venta con responsabilidad propia"),
            ("Exclusividad no es obligación de comprar", "la exclusividad limita a quién se designa o con quién se compite; el mínimo de compra se pacta aparte"),
            ("Mercado B2G no es mercado B2B con un cliente público", "añade licitación, probidad, transparencia y reglas de integridad que condicionan la oferta"),
            ("Venta directa no es venta sin intermediarios", "el principal puede usar equipos propios, pero igual depende de canales de captación y de terceros operativos"),
        ],
        metodo=[
            "identificar la actividad concreta que realiza el intermediario con el comprador",
            "preguntar si puede obligar al principal y dentro de qué límites",
            "preguntar si tiene interés económico en la decisión del comprador y si lo declara",
            "clasificar el mercado: B2B, B2C o B2G, y revisar las reglas propias de cada uno",
            "verificar si el producto o la actividad requieren autorización o supervisión sectorial",
            "elegir entre venta directa, indirecta o por agente con un cálculo de ingreso neto",
            "pactar exclusividad, mínimos, territorio y revisión por escrito",
            "documentar las funciones retenidas y las delegadas, incluida la ejecución contractual",
        ],
        matriz_intro="La misma frase («le ayudo a conseguir el producto») puede ser cualquiera de los seis verbos. La tabla indica qué verbo es, qué exige y qué hacer cuando faltan requisitos.",
        matriz=[
            ("Difunde un catálogo y pasa datos de contacto", "promoción", "no necesita facultad; debe decir de quién es la oferta", "no presentar la oferta como propia"),
            ("Sugiere una marca a un cliente tras escuchar su necesidad", "recomendación", "declarar la comisión si la hay y los criterios usados", "abstenerse si el producto no calza"),
            ("Discute plazo y precio dentro de un rango fijado por el principal", "negociación con facultad limitada", "facultad escrita y rango; escalar fuera del rango", "no aceptar condiciones fuera del poder"),
            ("Firma una orden de compra a nombre del principal", "representación con facultad de concluir", "poder suficiente y límites claros", "detener el cierre si el poder no existe"),
            ("Ofrece pólizas de seguro a clientes de una empresa", "intermediación regulada", "autorización y registro conforme a la regulación vigente", "no ofrecer; derivar al intermediario autorizado"),
            ("Entrega el producto, factura y atiende la garantía", "ejecución contractual", "responsabilidad operativa pactada y posventa", "declarar en el contrato quién responde"),
            ("Vende a una municipalidad mediante licitación pública", "mercado B2G", "inscripción, bases, plazos e integridad", "no ofrecer fuera del procedimiento"),
            ("Vende a una persona natural con publicidad y condiciones de contrato", "mercado B2C", "información veraz, condiciones claras y derechos del consumidor", "no usar presión ni letra chica engañosa"),
            ("Vende a una empresa mediana con comité de compra y contrato negociado", "mercado B2B", "mapa de decisores, contrato y buena fe comercial", "no prometer lo que el principal no firmó"),
            ("Designa a un segundo agente en un territorio con exclusividad", "incumplimiento de la exclusividad", "revisar la cláusula y la causal de pérdida", "negociar antes de actuar y documentar"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA (datos sintéticos) vende un módulo de software de gestión a un municipio por $12.000.000. Evalúa tres caminos para esa operación B2G. Directo: un vendedor interno con costo de venta de 14 % del precio. Indirecto con distribuidor: Ruta Andina vende al distribuidor con 25 % de descuento y gasta 3 % de ese valor en soporte. Por agente: comisión de 10 % del precio. En directo y por agente, la probabilidad esperada de incobrable es de 2 %; el distribuidor asume su propio riesgo.",
            pasos=[
                "Costo de venta directa: 14 % × 12.000.000 = $1.680.000, de modo que el ingreso antes de riesgo es 12.000.000 − 1.680.000 = $10.320.000.",
                "Riesgo de crédito esperado en directo: 2 % × 12.000.000 = $240.000; ingreso esperado = 10.320.000 − 240.000 = $10.080.000.",
                "Camino indirecto: el distribuidor compra a 12.000.000 × (1 − 0,25) = $9.000.000; el soporte cuesta 3 % × 9.000.000 = $270.000; el ingreso esperado es 9.000.000 − 270.000 = $8.730.000.",
                "Camino por agente: comisión de 10 % × 12.000.000 = $1.200.000; ingreso antes de riesgo = $10.800.000; menos el riesgo esperado de $240.000, el ingreso esperado es $10.560.000.",
                "Comparación: agente $10.560.000, directo $10.080.000, distribuidor $8.730.000. La diferencia entre agente y distribuidor es $1.830.000 por operación.",
                "Se verifican límites: el agente debe tener inscripción y conocer las reglas de compra pública; el distribuidor queda a cargo del contrato con el municipio y del riesgo de pago.",
            ],
            resultado="Por agente conviene más a Ruta Andina en esta operación ($10.560.000), pero el cálculo no incluye el control sobre el precio ni la relación con el cliente, que el distribuidor sacrifica y el agente conserva. La decisión final requiere sumar los criterios no monetarios y la capacidad real del agente para cumplir las reglas del mercado público.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina vende una suscripción mensual de $1.200.000 a empresas. Una opción es sostener un equipo de ventas directo con costo fijo de $6.000.000 por mes. La otra es pagar a agentes 10 % de comisión por venta, sin costo fijo. ¿A partir de cuántas ventas mensuales conviene el equipo directo?",
            pasos=[
                "Comisión por venta del agente: 10 % × 1.200.000 = $120.000.",
                "Costo mensual del agente con n ventas: 120.000 × n. Costo del equipo directo: $6.000.000 fijo, sin costo variable en este ejemplo.",
                "Se igualan costos: 120.000 × n = 6.000.000, luego n = 50 ventas al mes.",
                "Con 30 ventas: agente cuesta 3.600.000 y directo 6.000.000, conviene el agente por 2.400.000.",
                "Con 70 ventas: agente cuesta 8.400.000 y directo 6.000.000, conviene el directo por 2.400.000.",
                "Se agrega el límite del modelo: el equipo directo no tiene costo variable ni límite de capacidad aquí; en la realidad 70 ventas pueden exigir más vendedores, lo que mueve el punto de equilibrio.",
            ],
            resultado="El equipo directo se paga a partir de 50 ventas mensuales. Por debajo, el agente es más barato y traslada el riesgo del volumen; por encima, el costo fijo se diluye. La lección es que la elección entre canales es un cálculo de volumen y no una preferencia de estilo.",
        ),
        codigo=dict(
            titulo="Clasificador de actividad comercial y punto de equilibrio entre canales",
            lenguaje="python",
            fuente="""def clasificar(obliga, interes_economico, concluye, producto_regulado, toma_propiedad):
    etiquetas = []
    if toma_propiedad:
        etiquetas.append("distribucion (compra y reventa)")
    elif obliga and concluye:
        etiquetas.append("representacion con facultad de concluir")
    elif concluye is False and obliga is False:
        etiquetas.append("promocion o recomendacion")
    if interes_economico:
        etiquetas.append("declarar la comision antes de recomendar")
    if producto_regulado:
        etiquetas.append("verificar autorizacion sectorial antes de ofrecer")
    return etiquetas


def equilibrio(fijo, precio, tasa):
    comision = precio * tasa
    return fijo / comision


casos = {
    "Difunde catalogo": (False, False, False, False, False),
    "Recomienda con comision": (False, True, False, False, False),
    "Firma orden a nombre del principal": (True, True, True, False, False),
    "Ofrece seguros": (False, True, False, True, False),
}
for nombre, args in casos.items():
    print(nombre, "->", clasificar(*args))

print("Equilibrio de ventas:", equilibrio(6_000_000, 1_200_000, 0.10))
""",
            explicacion="El clasificador no sustituye el análisis jurídico: sólo obliga a hacerse las preguntas en orden. Prueba otras combinaciones y comprueba que ofrecer un producto regulado siempre dispara la verificación de autorización.",
        ),
        glosario=[
            ("representación", "representation", "facultad de obligar al principal frente a terceros"),
            ("promoción", "promotion", "difusión de una oferta sin facultad de concluir"),
            ("recomendación", "recommendation", "sugerencia de una opción a un comprador, con o sin interés económico"),
            ("negociación", "negotiation", "discusión de términos para llegar a un acuerdo"),
            ("intermediación regulada", "regulated intermediation", "actividad que exige autorización o supervisión sectorial"),
            ("venta directa", "direct sales", "venta realizada por el propio personal del principal"),
            ("venta indirecta", "indirect sales", "venta a través de terceros que compran, revenden o representan"),
            ("exclusividad", "exclusivity", "compromiso recíproco sobre territorio, cartera o líneas"),
            ("licitación", "tender", "procedimiento competitivo de compra, propio del mercado público"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "régimen de mandato, de poderes de representación y de la regulación de cada actividad intermediada"),
            ("commerce-operating-system", "diseño operativo del comercio: canales, pedidos y ejecución contractual"),
            ("finance-and-banking-evolution-program", "teoría de los productos financieros cuya intermediación está regulada"),
        ],
        casos=[
            ("básico", "Una vendedora de Ruta Andina promete a un cliente descuento de 20 % y entrega en 48 horas. Su política sólo la autoriza a ofrecer hasta 10 % y no controla despachos.", "Excedió su facultad. Se retoma la conversación con el cliente, se aclara el descuento autorizado y se escala la solicitud al principal. La empresa revisa por qué el cliente creyó que ella podía obligar: el límite debe estar escrito y ser conocido."),
            ("intermedio", "Un asesor de una federación gremial recomienda a sus socios un proveedor de maquinaria y cobra una comisión que el proveedor no declara en su comunicación.", "El interés económico oculta la naturaleza de la recomendación. Se corrige declarando la comisión antes de recomendar, se ofrecen al menos dos alternativas comparables y se documenta el criterio. Si el socio no es el destinatario adecuado, el asesor se abstiene."),
            ("avanzado", "Un consultor de ventas a pymes ofrece además, a sus clientes, un seguro de vida colectivo, y gana comisión de una aseguradora. No tiene registro de intermediario.", "Ofrecer seguros es una intermediación regulada: sin autorización no puede hacerlo, por mucha relación de confianza que tenga. Se suspende la oferta, se deriva al cliente a un corredor autorizado, se revisa el acuerdo con la aseguradora y se verifica en la regulación vigente qué requisitos faltan."),
        ],
        riesgos=[
            ("Jurídico", "Obligar al principal sin facultad, ofrecer productos regulados sin autorización o ignorar los deberes de información al consumidor ({n:ley-19496}) expone a nulidad, indemnización y sanciones."),
            ("Ético", "Presentar como asesoría neutral una recomendación pagada, o presionar a un comprador para que firme, contradice el interés del cliente."),
            ("Comercial", "Elegir un canal sin cálculo de ingreso neto o designar una exclusividad sin mínimos puede inmovilizar un territorio sin retorno."),
            ("Reputacional", "Un intermediario que oculta su comisión o excede su autoridad erosiona la confianza en el principal y en toda la red."),
        ],
        ejercicios=[
            "Clasifica diez frases de venta («le dejo mi catálogo», «le recomiendo este modelo», «firme aquí a nombre de la empresa», «le consigo el seguro») en uno de los seis verbos y justifica.",
            "Redacta un poder de representación ficticio con monto máximo, descuento máximo, territorio y productos; identifica qué ocurriría si un agente lo excede.",
            "Calcula el ingreso esperado por operación para venta directa, indirecta y por agente con tus propias cifras, y compara con el ejemplo de la clase.",
            "Halla el punto de equilibrio entre un equipo fijo de $4.500.000 mensuales y una comisión de 12 % sobre un ticket de $900.000.",
            "Escribe una advertencia de divulgación de incentivo para un recomendador que cobra comisión del vendedor.",
            "Lista cinco preguntas que haces antes de ofrecer un producto de seguros, crédito o inversión, y qué respuesta te haría abstenerte.",
        ],
        errores=[
            ("Dar por supuesto que el vendedor puede cerrar", "Pregunta y deja por escrito la facultad, el monto y el descuento máximo."),
            ("Presentar una comisión como si fuera una recomendación neutral", "Declara el interés económico antes de recomendar."),
            ("Elegir canal sin calcular", "Compara ingreso neto por operación y volumen mínimo antes de decidir."),
            ("Suponer que la relación de confianza reemplaza la autorización", "En seguros, valores y crédito, la actividad exige requisitos propios."),
            ("Pactar exclusividad sin mínimos", "Define mínimos de venta, causales de pérdida de exclusividad y plazo de revisión."),
            ("Mezclar venta y ejecución sin decirlo", "Declara quién entrega, factura, cobra y responde por la garantía."),
        ],
        rubrica=[
            ("Distinción de verbos", "30 %", "clasifica cada actividad en representación, promoción, recomendación, negociación, intermediación regulada o ejecución"),
            ("Análisis de mercado y canal", "25 %", "reconoce B2B, B2C y B2G y calcula la venta directa, indirecta y por agente"),
            ("Autoridad y exclusividad", "25 %", "define facultad, mínimos y territorio por escrito"),
            ("Prudencia regulatoria", "20 %", "se abstiene y deriva cuando falta autorización"),
        ],
        preguntas=[
            "¿Por qué la facultad de obligar al principal es la pregunta que separa la representación de la promoción?",
            "¿Qué obligación nace cuando quien recomienda cobra una comisión del vendedor?",
            "¿Qué distingue a la intermediación regulada y por qué se verifica por el producto y no por el oficio?",
            "¿Qué cambia entre B2B, B2C y B2G en materia de deberes de información y de procedimiento?",
            "¿Qué ventajas y riesgos tiene la exclusividad y qué pactos la hacen sostenible?",
            "¿Cómo se decide entre venta directa, indirecta y por agente con un cálculo de punto de equilibrio?",
        ],
        normas=["ley-19496", "ley-19628", "ley-21521"],
        refs=[("miller-heiman", "roles-compra"), ("fisher-ury", "intereses"), ("williamson", "costos-de-transaccion"), ("coughlan-channels", "flujos-de-canal")],
    ),
    dict(
        n="03", slug="contratos-de-agencia-mandato-y-comision-mercantil",
        titulo="Contratos de agencia, mandato y comisión mercantil",
        nivel="2 · Aplicación", anfitriona="10.09", lab="03",
        pregunta="¿Qué contrato une al principal con quien vende por él, qué cláusulas deciden quién gana y quién pierde, y cómo se leen antes de firmar?",
        tesis="El contrato es la herramienta que convierte una relación de confianza en una relación gobernable. Para quien representa, comisiona o intermedia, tres figuras organizan la conversación: el mandato (actuar por cuenta de otro), la comisión mercantil (contratar en nombre propio por cuenta de otro) y la agencia comercial (promover o concluir operaciones de modo independiente y estable). En Chile el marco de referencia es el Código de Comercio para el mandato y la comisión; la agencia no tiene un estatuto equivalente al europeo, por lo que se construye con autonomía contractual y se compara con la Directiva 86/653/CEE sólo como referencia. La clase enseña a leer y negociar las cláusulas que importan: territorio, exclusividad, cartera, comisión, terminación, no competencia, confidencialidad y reversión. Es formación comercial, no asesoría jurídica: el texto vigente y un abogado mandan.",
        resultados=[
            "distinguir mandato, comisión mercantil y agencia comercial según en nombre de quién se contrata y quién responde frente al tercero",
            "leer un contrato de agencia e identificar las cláusulas de territorio, exclusividad, cartera, comisión, terminación y no competencia",
            "calcular una comisión escalonada con territorio y exclusividad y medir el efecto de cada cláusula en el ingreso",
            "comparar la protección chilena con la Directiva 86/653/CEE como ejercicio de derecho comparado, sin importarla",
            "redactar una lista de cláusulas a negociar y reconocer las que deben revisarse con un abogado",
        ],
        def_simple="Un contrato de agencia o de comisión dice quién vende, en nombre de quién, en qué zona, con qué cartera, cuánto cobra, qué pasa si el cliente devuelve y cómo se termina la relación.",
        def_formal="El mandato es el contrato por el cual una persona confía la gestión de uno o más negocios a otra que actúa por su cuenta y riesgo; en materia mercantil, la comisión es el mandato en que el comisionista contrata en su propio nombre por cuenta del comitente y queda obligado directamente frente al tercero. La agencia comercial es una relación atípica de colaboración estable, independiente y remunerada, por la cual el agente promueve o concluye operaciones por cuenta del principal y se rige por lo pactado, por las normas generales de los contratos y, por analogía, por las del mandato. La calificación depende del contenido real del contrato y no de su nombre.",
        conceptos=[
            ("mandato", "contrato por el cual una persona confía la gestión de negocios a otra que actúa por cuenta y riesgo de la primera"),
            ("comisión mercantil", "mandato mercantil en que el comisionista contrata en su nombre y responde frente al tercero"),
            ("contrato de agencia", "colaboración independiente y estable en que el agente promueve o concluye operaciones por cuenta del principal"),
            ("territorio", "zona geográfica o segmento dentro del cual se reconoce la comisión y, en su caso, la exclusividad"),
            ("cartera de clientes", "conjunto de clientes captados o atribuidos al agente, con reglas de titularidad y de continuidad"),
            ("exclusividad", "compromiso recíproco de no designar a otro agente ni competir en el territorio o la línea"),
            ("indemnización por clientela", "compensación por la clientela que el agente aportó y que el principal seguirá aprovechando tras el término"),
            ("pacto de no competencia", "restricción posterior al contrato que limita al agente a trabajar con competidores por un plazo, zona y objeto acotados"),
            ("pacto de reversión", "regla por la cual la comisión ya pagada se devuelve o compensa cuando la venta se anula, se devuelve o no se cobra"),
        ],
        fundamentos=[
            "La primera pregunta de cualquier contrato comercial es qué clase de relación es. En el mandato, el mandatario actúa por cuenta del mandante; en el mandato con representación, además lo obliga ante terceros. En la comisión mercantil, el comisionista contrata en su nombre y por cuenta ajena, por lo que el tercero se obliga con él y no con el comitente; el comisionista responde por el cumplimiento y se cobra una comisión. En la agencia, el agente es un colaborador independiente y estable que promueve o concluye operaciones. Un contrato puede titularse «de representación» y funcionar como una relación laboral o una reventa; la calificación la decide el contenido, y por eso el primer análisis es de fondo y no de nombre.",
            "En Chile, el Código de Comercio regula el mandato comercial y la comisión mercantil: define sus partes, los deberes del mandatario y del comisionista (rendir cuentas, ceñirse a las instrucciones, proteger el interés del mandante), los efectos frente a terceros y la remuneración {n:codigo-comercio}. La agencia comercial como figura autónoma no cuenta con un estatuto como el de la Directiva europea; por ello se apoya en la autonomía de la voluntad, en las reglas generales de los contratos y, por analogía, en el mandato. Esto significa que la protección del agente depende, más que en otros sistemas, de lo que se pacte por escrito. Quien firma un contrato de agencia en Chile asume que cada cláusula que no se escribe, no existe. El texto vigente y un abogado deben confirmar el régimen aplicable al caso.",
            "La frontera con la relación laboral es un tema de realidad más que de nombre. Si la persona cumple horario fijo, recibe órdenes continuas, usa herramientas del principal y no puede organizar su trabajo, hay indicios de subordinación y dependencia, y el derecho del trabajo puede aplicar con sus derechos y cotizaciones, aunque el contrato diga lo contrario ({n:codigo-trabajo}). Un agente genuino organiza su actividad, usa sus medios, puede atender a varios principales (salvo exclusividad pactada) y asume el riesgo del resultado. El principal que quiere un agente debe aceptar el costo de esa independencia: menos control del tiempo, a cambio de menos obligaciones laborales. Mezclar ambas es el error más repetido.",
            "El territorio y la exclusividad son las cláusulas que más dinero mueven. El territorio define dónde se reconoce la comisión: una región, una ciudad, un segmento de clientes, una línea de productos. La exclusividad define si el principal puede vender por sí mismo o a través de otros dentro de ese territorio. Hay tres variantes que conviene separar: exclusividad del agente (el principal no designa a otro), exclusividad plena (el principal tampoco vende directamente) y ausencia de exclusividad. La diferencia se mide en dinero: bajo exclusividad plena el agente comisiona sobre toda venta del territorio, aun la que el principal logra sin su ayuda, y el ejemplo numérico de la clase muestra cuántos millones de ingreso cambian por esa sola cláusula.",
            "La cartera de clientes debe tratarse con la misma precisión. El contrato puede decir que los clientes pertenecen al principal, que el agente los administra y que, al terminar, el principal los conserva; o puede asignar al agente una cartera propia que lo acompañará. Entre ambos extremos hay mixtos: clientes captados por el agente comisionan mientras dure la relación y por un periodo tras el término; clientes aportados por el principal comisionan si el agente los atiende. Un registro de la cartera con fechas de alta, responsable y origen evita conflictos posteriores. Los datos personales de los clientes y los secretos comerciales deben tratarse según las normas de datos personales y confidencialidad ({n:ley-21719}, {n:ley-19628}).",
            "La cláusula de comisión es el corazón económico. Debe decir sobre qué base se calcula (ventas netas facturadas, cobradas o utilidad), a qué tasa (fija, escalonada o por producto), cuándo se devenga (al pedido, a la entrega, al cobro), cuándo se paga (mensual, trimestral), qué ocurre con devoluciones, descuentos y notas de crédito, y qué ocurre con las ventas anteriores al término que se cobran después. La teoría de agencia muestra que el principal no puede observar todo el esfuerzo del agente y por eso usa la comisión como mecanismo de alineamiento, pero que ese mecanismo traslada riesgo al agente y produce efectos no deseados si se diseña mal: el agente empuja lo que paga más, no lo que conviene al cliente.",
            "La terminación es el momento en que el contrato muestra su verdadera distribución de riesgos. Un contrato por plazo fijo termina por vencimiento; uno indefinido exige preaviso razonable; ambos pueden terminar por incumplimiento grave. Las preguntas que importan son: ¿cuánto preaviso?, ¿qué comisiones se pagan después del término por ventas ya generadas?, ¿qué ocurre con los clientes captados?, ¿hay indemnización? En Europa, la Directiva 86/653/CEE reconoce un régimen de indemnización o compensación por la clientela que el agente aportó y que el principal seguirá aprovechando, con topes referidos a la remuneración media anual de los últimos años. En Chile, salvo pacto o norma aplicable, no puede darse por supuesto: debe pactarse.",
            "Las cláusulas de protección del principal también merecen cuidado. La confidencialidad protege listas de precios, costos, clientes y estrategia durante y después del contrato. La no competencia limita al agente a trabajar con competidores tras el término; para ser razonable debe limitarse en plazo, territorio y objeto, y compensarse cuando afecta significativamente su sustento. Una restricción amplia, indefinida y sin compensación tiene riesgo de ser considerada excesiva o afectar la libertad de trabajo y la libre competencia. Para el agente, la lectura práctica es negociar plazos cortos, objeto acotado y compensación explícita; para el principal, redactar sólo lo que puede defender.",
            "Los pactos de reversión cierran el círculo económico. Una venta puede anularse, devolverse parcialmente o quedar incobrable después de que la comisión se pagó. Sin pacto, la discusión será sobre quién soporta esa pérdida. Con pacto, se define un plazo de reversión, una base (porcentaje devuelto o no cobrado) y un mecanismo de compensación (descuento en la próxima liquidación). La regla justa distingue el riesgo comercial normal del que corresponde al principal (error de despacho, producto defectuoso) y del que corresponde al agente (venta a un cliente que él garantizó o que había advertencias claras de falta de pago). La claridad de esta regla evita litigios y mejora la confianza.",
            "Finalmente, el contrato es una herramienta de gobierno, no sólo de defensa. Una buena práctica comienza con un acta de objetivos (metas, informes, reuniones de revisión), sigue con un mecanismo de resolución de diferencias (escalamiento, mediación o arbitraje antes de acciones judiciales) y termina con una cláusula de revisión periódica. En contratos transfronterizos, la elección de ley y de foro no siempre neutraliza normas imperativas de protección del agente, como lo muestra la jurisprudencia europea. Un programa de intermediación serio no confía en la memoria, la amistad ni la buena voluntad: escribe lo pactado y lo revisa cada año con las partes.",
        ],
        distinciones=[
            ("Mandato no es comisión", "el mandatario actúa por cuenta del mandante y, con representación, lo obliga; el comisionista contrata en su nombre y responde frente al tercero"),
            ("Agencia no es empleo", "el agente es independiente y soporta el riesgo; el trabajador es subordinado y dependiente aunque el contrato diga otra cosa"),
            ("Exclusividad del agente no es exclusividad plena", "en la primera el principal no designa a otro agente; en la segunda tampoco vende por sí mismo en el territorio"),
            ("Comisión devengada no es comisión pagada", "devengo y pago pueden ocurrir en momentos distintos y la reversión opera sobre lo ya pagado"),
            ("Indemnización pactada no es indemnización legal", "en Chile lo habitual es pactarla; la Directiva europea es un referente comparado, no una norma chilena"),
            ("No competencia no es confidencialidad", "la primera limita la actividad futura; la segunda protege información y puede ser indefinida si el secreto lo es"),
        ],
        metodo=[
            "calificar la relación por su contenido: mandato, comisión, agencia, reventa o empleo",
            "mapear la facultad de representación: qué puede cerrar, hasta qué monto y con qué firma",
            "definir territorio, línea y tipo de exclusividad y registrar la cartera inicial",
            "construir la cláusula de comisión con base, tasa, devengo, pago, devoluciones y reversión",
            "fijar plazo, preaviso, causales de terminación y comisiones posteriores al término",
            "acotar la no competencia en plazo, territorio y objeto y establecer su compensación",
            "pactar confidencialidad, tratamiento de datos personales y mecanismo de solución de diferencias",
            "someter el texto final a revisión jurídica y calendarizar una revisión anual",
        ],
        matriz_intro="Antes de firmar, cada cláusula debe leerse como una pregunta sobre quién carga el riesgo. La tabla resume qué pregunta responde cada una y qué hacer si falta.",
        matriz=[
            ("Territorio y exclusividad", "dónde se reconoce la comisión y quién puede vender", "territorio escrito y tipo de exclusividad definidos", "si falta, el agente puede trabajar sin protección"),
            ("Cartera de clientes", "quién es titular de la relación y qué pasa al término", "registro con origen, fecha y responsable", "si falta, nacen disputas por clientes captados"),
            ("Base y tasa de comisión", "sobre qué se paga y con qué porcentaje", "base cobrada o facturada, tasas escalonadas", "si falta, el ingreso real sorprende al agente"),
            ("Devengo y pago", "cuándo nace el derecho y cuándo se liquida", "momento de devengo y calendario de pago", "si falta, hay mora y discusión sobre comisiones tardías"),
            ("Reversión", "qué ocurre si la venta se anula o no se cobra", "plazo, base y compensación acordados", "si falta, el principal retiene o el agente acumula deuda"),
            ("Terminación e indemnización", "cuánto preaviso, qué comisiones posteriores y qué compensación", "preaviso, causales y fórmula pactada", "si falta, el agente pierde su cartera sin compensación"),
            ("No competencia y confidencialidad", "qué se protege y por cuánto tiempo", "plazo, territorio y objeto acotados; compensación", "si falta, la cláusula puede ser inexigible o abusiva"),
            ("Ley, foro y solución de diferencias", "dónde y cómo se resuelven los conflictos", "escalamiento y mediación previos", "si falta, un conflicto escala a litigio costoso"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA (datos sintéticos) firma con un agente un contrato de agencia exclusiva para la Región Metropolitana y Valparaíso. La comisión es de 8 % sobre ventas netas cobradas hasta $50.000.000 por trimestre y de 10 % sobre el exceso. En el trimestre, las ventas en el territorio fueron: $55.000.000 generadas por el agente y $20.000.000 que Ruta Andina vendió directamente a clientes del territorio. Hubo $3.000.000 de devoluciones sobre las ventas del agente. Hubo además $15.000.000 de ventas fuera del territorio, que no comisionan. Se compara la cláusula bajo dos redacciones: con exclusividad plena (comisiona toda venta del territorio) y sin ella (comisiona sólo las ventas del agente).",
            pasos=[
                "Base con exclusividad plena: 55.000.000 + 20.000.000 − 3.000.000 = $72.000.000. Las ventas fuera de territorio ($15.000.000) se excluyen.",
                "Tramo 1: 8 % × 50.000.000 = $4.000.000. Tramo 2: 10 % × (72.000.000 − 50.000.000) = 10 % × 22.000.000 = $2.200.000.",
                "Comisión total con exclusividad plena: 4.000.000 + 2.200.000 = $6.200.000.",
                "Base sin exclusividad plena: 55.000.000 − 3.000.000 = $52.000.000.",
                "Tramo 1: 8 % × 50.000.000 = $4.000.000. Tramo 2: 10 % × 2.000.000 = $200.000. Total: $4.200.000.",
                "Diferencia atribuible a la cláusula de exclusividad plena: 6.200.000 − 4.200.000 = $2.000.000 por trimestre, es decir $8.000.000 al año con ese volumen.",
                "Comisión efectiva sobre la base: 6.200.000 / 72.000.000 = 8,61 % con exclusividad plena y 4.200.000 / 52.000.000 = 8,08 % sin ella.",
            ],
            resultado="La cláusula de exclusividad plena aporta $2.000.000 trimestrales al agente, casi un tercio de su comisión. El principal, por su parte, acepta pagar comisión por ventas que no generó. Por eso la cláusula debe negociarse con mínimos de venta, causales de pérdida de exclusividad y plazo de revisión.",
        ),
        ejemplo2=dict(
            enunciado="El contrato anterior termina por decisión de Ruta Andina. Las comisiones anuales del agente en los últimos cinco años fueron, en millones de pesos: 8, 6, 10, 12 y 14. Las comisiones de los últimos doce meses suman $14.000.000. El contrato pacta una indemnización de tres meses de comisión media y un pacto de reversión: si una venta se devuelve dentro de 60 días, se reversa la comisión pagada. Un cliente devolvió ventas por $6.000.000, comisionadas a 8 %. Se calcula (1) la referencia comparada de la Directiva 86/653/CEE, (2) la indemnización pactada y (3) la reversión.",
            pasos=[
                "Referencia comparada: la Directiva fija como tope de la indemnización una anualidad calculada sobre la remuneración media anual de los últimos cinco años. Media = (8 + 6 + 10 + 12 + 14) / 5 = 50 / 5 = $10.000.000. Es sólo un ejercicio de comparación, no un derecho en Chile.",
                "Indemnización pactada en el contrato: tres meses de comisión media. Comisión media mensual de los últimos doce meses = 14.000.000 / 12 = $1.166.667. Tres meses: $3.500.000.",
                "Diferencia entre la referencia europea y lo pactado: 10.000.000 − 3.500.000 = $6.500.000. Sirve de argumento de negociación, no de derecho exigible.",
                "Reversión: la comisión pagada sobre la venta devuelta fue 8 % × 6.000.000 = $480.000. Se compensa en la última liquidación.",
                "Liquidación final: comisiones pendientes por ventas anteriores al término, menos la reversión de $480.000, más la indemnización de $3.500.000. La reversión reduce el pago final y debe constar en la liquidación.",
                "Si el contrato no hubiera pactado indemnización ni reversión, el agente no tendría base para exigir lo primero y el principal tendría que reclamar lo segundo por vía de enriquecimiento o de cobro: se resolverían por discusión y no por regla.",
            ],
            resultado="El contrato que se escribe protege a las dos partes: el agente recibe $3.500.000 por la clientela y el principal recupera $480.000 por la venta devuelta. La referencia europea de $10.000.000 muestra cuánta protección pierde el agente chileno que no negocia la cláusula.",
        ),
        codigo=dict(
            titulo="Comisión escalonada con territorio, exclusividad y reversión",
            lenguaje="python",
            fuente="""def comision_escalonada(base, tramos):
    # tramos: lista de (tope_acumulado o None, tasa)
    total, anterior = 0.0, 0
    for tope, tasa in tramos:
        limite = base if tope is None else min(base, tope)
        if limite > anterior:
            total += (limite - anterior) * tasa
            anterior = limite
    return round(total)


def fmt(x):
    return f"{x:,}".replace(",", ".")


tramos = [(50_000_000, 0.08), (None, 0.10)]
agente, directo, devoluciones = 55_000_000, 20_000_000, 3_000_000

con_excl = comision_escalonada(agente + directo - devoluciones, tramos)
sin_excl = comision_escalonada(agente - devoluciones, tramos)
print("Con exclusividad plena:", fmt(con_excl))
print("Sin exclusividad plena:", fmt(sin_excl))
print("Efecto de la clausula:", fmt(con_excl - sin_excl))

media_mensual = 14_000_000 / 12
print("Indemnizacion 3 meses:", fmt(round(3 * media_mensual)))
print("Referencia 5 anios:", fmt(round(sum([8, 6, 10, 12, 14]) / 5 * 1_000_000)))
print("Reversion:", fmt(round(0.08 * 6_000_000)))
""",
            explicacion="Modifica los tramos, el volumen directo o los porcentajes y observa qué cláusula cambia más el ingreso. Esta es la forma de preparar una negociación: poner cifras a cada redacción antes de aceptar una.",
        ),
        glosario=[
            ("mandato", "mandate", "encargo de gestión de negocios por cuenta de otro"),
            ("comisión mercantil", "commission agency", "mandato en que el comisionista contrata en su nombre por cuenta ajena"),
            ("contrato de agencia", "agency agreement", "colaboración independiente y estable para promover o concluir operaciones"),
            ("principal", "principal", "parte por cuenta de la cual actúa el agente"),
            ("indemnización por clientela", "goodwill indemnity", "compensación por la clientela aportada que el principal seguirá aprovechando"),
            ("pacto de no competencia", "non-compete covenant", "restricción posterior al contrato sobre actividad con competidores"),
            ("reversión de comisión", "commission clawback", "devolución o compensación de comisión por venta anulada o no cobrada"),
            ("exclusividad", "exclusivity", "compromiso de no designar a otro agente ni competir en el territorio"),
            ("preaviso", "notice period", "anticipación con que una parte avisa la terminación"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "teoría de contratos, mandato, representación, cláusulas penales y derecho comparado"),
            ("modern-business-creation-program", "estructura jurídica y gobierno de una empresa que opera con agentes"),
            ("executive-leadership-founder-program", "decisiones de negociación y gobierno de socios comerciales de largo plazo"),
        ],
        casos=[
            ("básico", "Un agente nuevo recibe un contrato de una página que dice «comisión de 8 % por ventas», sin base, devengo, territorio ni terminación.", "El texto es insuficiente. Se pide una versión con base de cálculo (ventas netas cobradas), momento de devengo, territorio, exclusividad, preaviso y reversión, y se advierte que lo no escrito no se reclamará. Ninguna firma debe hacerse sin esas respuestas."),
            ("intermedio", "El principal incorpora en el contrato una no competencia de cinco años en todo el país, sin compensación, para un agente que trabaja en una sola región.", "La restricción es desproporcionada en plazo, territorio y objeto. Se propone limitar a doce meses, a la región y a productos directamente competidores, con compensación proporcional. La razonabilidad aumenta la probabilidad de que la cláusula sea respetada y defendible."),
            ("avanzado", "Un fabricante extranjero propone a Ruta Andina un contrato de representación con ley extranjera y foro en otro país, sin indemnización, y exige exclusividad plena y no competencia posterior de dos años.", "Se revisan las cláusulas una a una, se pide al menos una compensación por clientela y mínimos de venta, se contrasta si hay normas imperativas aplicables y se somete el texto a revisión jurídica. Se compara la Directiva como referencia. La exclusividad plena con no competencia sin compensación traslada todo el riesgo al agente."),
        ],
        riesgos=[
            ("Jurídico", "Calificar mal la relación (agencia, mandato, comisión o empleo) o omitir cláusulas esenciales deja al agente o al principal sin protección; el Código de Comercio ({n:codigo-comercio}) y el derecho del trabajo ({n:codigo-trabajo}) condicionan el diseño."),
            ("Ético", "Aprovechar la asimetría para imponer cláusulas que el agente no entiende, o pagar tarde y compensar mal, traslada el riesgo al más débil."),
            ("Comercial", "Una exclusividad sin mínimos inmoviliza territorios; una comisión sin tramos adecuados desincentiva el crecimiento y empuja a vender lo más fácil."),
            ("Reputacional", "Los conflictos de terminación se conocen en el mercado de agentes; una mala reputación de principal encarece la captación de buenos representantes."),
        ],
        ejercicios=[
            "Califica tres relaciones descritas en un párrafo cada una como mandato, comisión, agencia, reventa o empleo y justifica con los criterios de la clase.",
            "Calcula la comisión escalonada del ejemplo con tramos de 7 % hasta $40.000.000 y 9 % sobre el exceso, para una base de $65.000.000.",
            "Calcula el efecto de la exclusividad plena si las ventas directas del principal en el territorio fueran de $35.000.000 y las del agente de $45.000.000.",
            "Redacta una cláusula de reversión con plazo, base y mecanismo de compensación, y explica qué riesgo comercial asigna a cada parte.",
            "Escribe una no competencia razonable para un agente: plazo, territorio, objeto y compensación, y justifica cada límite.",
            "Prepara tu lista de cinco cláusulas a negociar antes de firmar un contrato de agencia y la cifra que cada una cambia en tu ingreso.",
        ],
        errores=[
            ("Confiar en el nombre del contrato", "Califica por contenido: quién actúa, en nombre de quién y quién asume el riesgo."),
            ("Omitir el devengo y la reversión", "Define cuándo nace la comisión, cuándo se paga y qué ocurre si la venta se anula."),
            ("Aceptar exclusividad plena sin mínimos", "Pacta mínimos, causales de pérdida y plazo de revisión."),
            ("Redactar una no competencia desmedida", "Acota plazo, territorio y objeto, y compensa cuando afecta el sustento."),
            ("Importar la Directiva como si fuera derecho chileno", "Úsala como referencia comparada y contrasta el texto vigente aplicable."),
            ("Dejar la cartera sin registro", "Documenta origen, fecha y responsable de cada cliente."),
        ],
        rubrica=[
            ("Calificación de la relación", "25 %", "distingue mandato, comisión, agencia y empleo según el contenido"),
            ("Cláusulas y cálculo", "30 %", "construye comisión escalonada con territorio, exclusividad y reversión correctos"),
            ("Terminación y protecciones", "25 %", "pacta preaviso, indemnización, no competencia y confidencialidad razonables"),
            ("Prudencia jurídica", "20 %", "distingue derecho chileno de referencia comparada y recomienda revisión jurídica"),
        ],
        preguntas=[
            "¿En qué se distinguen el mandato, la comisión mercantil y la agencia en cuanto a quién contrata y quién responde frente al tercero?",
            "¿Qué indicios acercan una relación de agencia al derecho del trabajo y qué consecuencias tiene confundirlas?",
            "¿Cuánto cambia el ingreso del agente entre exclusividad del agente y exclusividad plena en el ejemplo, y por qué?",
            "¿Qué debe decir una cláusula de comisión para evitar sorpresas en base, devengo, pago y reversión?",
            "¿Qué uso es legítimo y qué uso es erróneo de la Directiva 86/653/CEE en un contrato chileno?",
            "¿Cómo se acota una no competencia para que sea razonable?",
        ],
        normas=["codigo-comercio", "codigo-trabajo", "ley-21719", "ley-19628"],
        refs=[("jensen-meckling", "costos-de-agencia"), ("eisenhardt-agency", "contrato-comportamiento-resultado"), ("ec-agentes-86-653", "indemnizacion-clientela"), ("williamson", "costos-de-transaccion")],
    ),
]
