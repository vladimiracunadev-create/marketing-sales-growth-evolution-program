# -*- coding: utf-8 -*-
"""Rutas profesionales — tercer bloque: intermediación comercial y canales.

Se agrega a `spec.roles.ROLES`. Misma estructura de campos que `roles.py` y `roles_b.py`, más tres
claves opcionales que enlazan cada ruta con la especialización transversal
`intermediacion-comercial-y-venta-especializada`:

- `espec_clases`: lista de (n, motivo) con las clases 01–12 de la especialización que recorre el rol.
- `espec_labs`: lista de (n, motivo) con los laboratorios 01–10 que practica.

Los rangos de ingreso son **orientativos**. En intermediación una parte importante de la remuneración
es variable (comisión, margen u honorario de éxito), de modo que el rango fijo describe sólo una porción.
"""

from spec.roles import SALARIO_DIRECCION, SALARIO_ENTRADA, SALARIO_MEDIO  # noqa: F401

ESPECIALIZACION = {
    "slug": "intermediacion-comercial-y-venta-especializada",
    "titulo": "Intermediación comercial, representación y venta especializada",
    "clases": {
        "01": ("mapa-de-profesiones-comerciales-de-intermediacion",
               "Mapa de profesiones comerciales de intermediación"),
        "02": ("representar-promover-recomendar-negociar-e-intermediar",
               "Representar, promover, recomendar, negociar e intermediar"),
        "03": ("contratos-de-agencia-mandato-y-comision-mercantil",
               "Contratos de agencia, mandato y comisión mercantil"),
        "04": ("distribucion-consignacion-franquicia-y-licenciamiento",
               "Distribución, mayoreo, consignación, franquicia y licenciamiento"),
        "05": ("marketplaces-referidos-afiliacion-y-servicios-tecnologicos",
               "Marketplaces, referidos, afiliación e intermediación de servicios tecnológicos y profesionales"),
        "06": ("comisiones-margenes-honorarios-y-success-fees",
               "Comisiones, márgenes, honorarios, retainers y success fees"),
        "07": ("recurrencia-reversion-gastos-y-rentabilidad-por-canal",
               "Ingresos recurrentes, reversión de comisiones, gastos y rentabilidad por cliente y canal"),
        "08": ("captacion-seleccion-de-proveedores-propuestas-y-crm",
               "Captación, calificación, selección de proveedores, propuestas, CRM y forecast del intermediario"),
        "09": ("comercio-internacional-y-representacion-de-proveedores-extranjeros",
               "Comercio internacional y representación de proveedores extranjeros"),
        "10": ("productos-financieros-y-bancarios-comunicacion-clara",
               "Productos financieros y bancarios: comunicación clara de costos, riesgos y condiciones"),
        "11": ("venta-consultiva-financiera-y-limites-con-la-asesoria",
               "Venta consultiva financiera y límites con la asesoría autorizada"),
        "12": ("etica-conflicto-de-interes-datos-posventa-y-reclamaciones",
               "Ética, conflicto de interés, protección de datos, posventa y reclamaciones"),
    },
    "labs": {
        "01": "Simulador de agente comercial independiente",
        "02": "Sistema de comisiones reproducible",
        "03": "Análisis de rentabilidad de una representación",
        "04": "CRM de intermediación comercial",
        "05": "Selección comparada de proveedores",
        "06": "Plan de ventas de productos bancarios",
        "07": "Simulador de venta consultiva financiera",
        "08": "Proyecto de representación comercial internacional",
        "09": "Caso de intermediación tecnológica",
        "10": "Caso de conflicto de interés y rechazo responsable de una venta",
    },
}

SALARIO_COMISION = """Región                      Fijo + comisión base   Con cartera consolidada
--------------------------  ---------------------  ------------------------
Chile                       CLP 0,9M – 1,6M/mes    CLP 1,8M – 4,0M/mes
LATAM (regional)            USD 800 – 1.600/mes    USD 2.000 – 5.000/mes
España                      EUR 20k – 32k/año      EUR 35k – 65k/año
Remoto (USD)                USD 28k – 50k/año      USD 55k – 110k/año

Parte relevante del ingreso es variable y puede ser cero en un mes sin ventas.
En representación puramente a comisión no hay fijo: el rango describe el ingreso
medio de quienes ya sostienen cartera, no el de quien empieza."""

SALARIO_CANAL = """Región                      Entrada / analista     Con 3–5 años
--------------------------  ---------------------  ------------------------
Chile                       CLP 1,0M – 1,6M/mes    CLP 2,0M – 3,4M/mes
LATAM (regional)            USD 900 – 1.700/mes    USD 2.000 – 4.000/mes
España                      EUR 24k – 33k/año      EUR 36k – 55k/año
Remoto (USD)                USD 32k – 55k/año      USD 60k – 100k/año"""

SALARIO_FINANCIERO = """Región                      Entrada (fijo + variable)  Con 3–5 años
--------------------------  -------------------------  ------------------------
Chile                       CLP 0,9M – 1,5M/mes        CLP 1,8M – 3,2M/mes
LATAM (regional)            USD 700 – 1.400/mes        USD 1.600 – 3.500/mes
España                      EUR 20k – 28k/año          EUR 30k – 50k/año

El variable depende de metas e incentivos; las políticas de incentivos
inadecuados que la regulación busca evitar limitan cuánto puede pesar.
No se incluye remoto en USD: la actividad regulada se ejerce bajo la
autorización de una jurisdicción concreta."""

ROLES_C = [
    # ------------------------------------------------------------------ 18
    dict(
        slug="agente-comercial-independiente",
        emoji="🪪",
        titulo="Agente comercial independiente, representante y comisionista",
        familia="Intermediación y canales",
        resumen=(
            "Quien vende por cuenta de otros sin ser su empleado: agente comercial, representante, "
            "comisionista, intermediario, agente de ventas independiente o consultor comercial. Su ingreso "
            "depende de comisiones, y su activo real es una cartera de clientes y la confianza de los "
            "proveedores que representa."
        ),
        nivel="Intermedio; se llega desde ejecutivo comercial con cartera propia o desde otra industria con red de contactos",
        foco="Contrato de representación, cartera, comisión, rentabilidad de cada representación y cumplimiento",
        credencial="Un análisis de rentabilidad de una representación con comisiones reproducibles y contrato revisado",
        que_es=[
            "El agente independiente es un pequeño negocio que vende el producto de otros. No tiene "
            "inventario ni producción; tiene acceso a compradores, conocimiento del mercado y capacidad de "
            "cerrar. A cambio recibe una comisión, un margen o un honorario. Esa diferencia con el empleado "
            "lo cambia todo: asume su propio costo de operar, su propia irregularidad de ingresos y su "
            "propia responsabilidad de cumplir.",
            "Dentro del oficio hay matices que el mercado mezcla y el contrato separa. Representar es "
            "obligar a otro frente al cliente; promover es dar a conocer; recomendar es orientar sin cerrar; "
            "negociar es acordar condiciones; intermediar es acercar partes. La comisión mercantil y el "
            "mandato tienen reglas propias en el derecho chileno; el programa enseña a leerlas como "
            "restricción de diseño del negocio, no a reemplazar a un abogado.",
            "La mayoría de los agentes fracasa por economía, no por falta de ventas: representa tres "
            "líneas que pagan poco, cobra con 90 días de retraso, pierde comisiones por reversiones que no "
            "había calculado y atiende a quien más grita. El agente que sobrevive sabe cuánto le deja cada "
            "representación y cuál debe soltar. La especialización de intermediación del programa "
            "dedica su laboratorio 03 exactamente a esa pregunta.",
        ],
        dia=[
            "**Revisión de cartera:** qué cliente compró, quién no recompra, qué comisión está pendiente de "
            "cobro y cuál fue revertida por una devolución.",
            "**Prospección propia:** nadie te asigna leads; construyes la lista, cuidas su licitud y "
            "abres conversaciones que el proveedor no puede abrir solo.",
            "**Propuestas por cuenta del proveedor:** armas la oferta con precios y condiciones que no son "
            "tuyos, y dejas claro hasta dónde puedes comprometer.",
            "**Conciliación de comisiones:** contrastas lo que dice tu registro con la liquidación del "
            "proveedor y reclamas diferencias con evidencia.",
            "**Gestión de la representación:** reuniones de seguimiento con el proveedor, forecast y "
            "evaluación de si la línea merece seguir en tu portafolio.",
        ],
        tecnico=[
            "**Lectura de un contrato de agencia o mandato.** Exclusividad, territorio, base de la "
            "comisión, plazo, causales de término, pacto de no competencia y compensaciones. No lo "
            "redactas; sí debes entenderlo antes de firmar.",
            "**Cálculo de comisiones.** Fijas, porcentuales, escalonadas, por renovación y con reversión. "
            "Debe poder reproducirse en una hoja o un script para conciliar con el proveedor.",
            "**Rentabilidad por representación y por cliente.** Comisión menos gastos comerciales y menos "
            "tiempo invertido; la métrica relevante es ingreso por hora y margen por línea.",
            "**Venta consultiva y negociación.** Diagnóstico antes de proponer; negociar sin exceder "
            "el mandato recibido.",
            "**CRM mínimo y forecast del intermediario.** Pipeline por representación, probabilidad "
            "honesta y fechas de cobro, no sólo de cierre.",
            "**Cumplimiento básico.** Protección de datos personales de los prospectos, veracidad de lo "
            "ofrecido, consumidor y, si corresponde, tributación del honorario.",
        ],
        herramientas=(
            "CRM:              HubSpot, Pipedrive o una hoja bien estructurada\n"
            "Comisiones:       hoja o script reproducible con reglas explícitas\n"
            "Contratos:        checklist de cláusulas y revisión legal puntual\n"
            "Propuestas:       plantilla por representación con alcance y exclusiones\n"
            "Finanzas:         registro de gastos comerciales y flujo de cobranza"
        ),
        blandas=[
            "**Disciplina de negocio propio.** Nadie fija tu agenda; sin rutina de prospección y cobro el "
            "ingreso se vuelve irregular.",
            "**Lealtad con criterio.** Representas al proveedor, pero no puedes engañar al cliente "
            "para vender; el conflicto aparece el primer día difícil.",
            "**Decir que no a una representación.** Soltar una línea que no rinde es una decisión "
            "comercial, no una derrota.",
            "**Tolerancia a la irregularidad.** Hay meses sin comisión; la reserva de caja es parte del "
            "oficio.",
        ],
        ruta=[
            ("01", "el sistema comercial completo, para saber qué parte de él representas ante el cliente"),
            ("08", "**la base**: prospección, discovery, propuesta y seguimiento como proceso reproducible"),
            ("09", "venta consultiva: diagnosticar antes de ofrecer lo que representas"),
            ("10", "negociación dentro del límite del mandato que el proveedor te dio"),
            ("11", "prospección ética: construir cartera propia sin vulnerar datos ni confianza"),
            ("16", "CRM y forecast: tu pipeline y tus comisiones por cobrar como sistema"),
            ("23", "compensación e incentivos: cómo se diseñan las comisiones que cobras y los sesgos que crean"),
            ("24", "cumplimiento normativo en Chile aplicado a quien vende por cuenta de otros"),
        ],
        clases=[
            ("01", "10", "Ventas transaccionales y consultivas: qué modelo de venta soporta tu representación"),
            ("08", "05", "Calificación de oportunidades: no gastar horas en cuentas que no comprarán"),
            ("08", "08", "Propuestas comerciales: alcance, exclusiones y límites de lo que puedes prometer"),
            ("10", "03", "BATNA: tu alternativa real frente al proveedor y frente al cliente"),
            ("11", "08", "Referidos: la fuente de cartera más barata y la más delicada éticamente"),
            ("16", "07", "Forecast: cuándo se cierra y, para ti, cuándo se cobra"),
            ("23", "05", "Compensación e incentivos: leer una comisión como diseño con sesgos"),
            ("24", "12", "Cumplimiento normativo en Chile: datos, consumidor y publicidad aplicados"),
        ],
        labs=["08", "10", "16"],
        espec_clases=[
            ("01", "mapa de las veinte profesiones comerciales y dónde cae la tuya"),
            ("02", "distinguir representar, promover, recomendar, negociar e intermediar"),
            ("03", "contratos de agencia, mandato y comisión mercantil"),
            ("06", "comisiones, márgenes, honorarios y success fees"),
            ("07", "reversión de comisiones y rentabilidad por cliente y canal"),
            ("08", "captación, propuestas, CRM y forecast del intermediario"),
            ("12", "conflicto de interés, datos, posventa y reclamaciones"),
        ],
        espec_labs=[
            ("01", "simulador de agente comercial independiente"),
            ("02", "sistema de comisiones reproducible"),
            ("03", "análisis de rentabilidad de una representación"),
            ("04", "CRM de intermediación comercial"),
        ],
        artefactos=[
            "Análisis de rentabilidad de una representación (laboratorio 03 de la especialización de intermediación) con comisión, gastos y horas",
            "Sistema de comisiones reproducible con reglas escalonadas y reversión, conciliable con el proveedor",
            "Checklist de revisión de un contrato de agencia o mandato, con cláusulas críticas y preguntas para el abogado",
            "CRM de intermediación con pipeline por representación y calendario de cobros",
            "Plan de ventas por representación con meta, cartera objetivo y regla de abandono de la línea",
        ],
        credenciales=[
            "**No existe un título de agente comercial que sustituya a una cartera real.** Lo que "
            "evalúan los proveedores es el historial de ventas por línea y la referencia de otros "
            "representados.",
            "**Portafolio** — un análisis de rentabilidad de una representación y un sistema de "
            "comisiones que cuadre con la liquidación demuestran oficio de negocio, no sólo de venta.",
            "**Revisión legal puntual** — haber pasado tus contratos por un abogado habla de criterio; "
            "la asesoría jurídica no la entrega este programa.",
        ],
        progresion=(
            "Agente con una representación → agente con portafolio de líneas complementarias → "
            "**agencia o red propia** con subagentes → distribución o [alianzas](alianzas-y-partnerships.md) "
            "si pasas de vender por otros a construir canal. También puedes volver al empleo como "
            "[ejecutivo comercial](ejecutivo-comercial.md) con cartera, o abrir camino hacia "
            "[comercio internacional](comercio-internacional.md)."
        ),
        salario=SALARIO_COMISION,
        mitos=[
            ("«Si vendo mucho, gano mucho.»",
             "Gana quien conserva la comisión después de devoluciones, gastos y cobranza tardía. Un volumen alto "
             "con márgenes bajos y reversiones frecuentes puede dejar menos que una cartera pequeña bien elegida."),
            ("«El contrato es un trámite.»",
             "Define exclusividad, territorio, base de comisión y lo que ocurre al terminar la relación; "
             "firmarlo sin leerlo es la causa más frecuente de conflictos con el proveedor."),
            ("«Representar varias líneas siempre diversifica.»",
             "Representar líneas que compiten entre sí crea conflicto de interés y puede violar pactos de "
             "exclusividad; diversificar exige complementariedad."),
            ("«Recomendar es lo mismo que asesorar.»",
             "Recomendar un producto propio de una línea que representas no es asesoría independiente; "
             "ocultar esa relación y su comisión es el origen de reclamos y sanciones."),
        ],
        honestidad=(
            "El programa entrega método de venta, cálculo de comisiones y lectura de contratos como criterio. "
            "No reemplaza la asesoría de un abogado ni de un contador, no te consigue representaciones y no "
            "prepara la tolerancia a meses sin ingreso. Lo que acredita son tus artefactos, no una "
            "habilitación. Los rangos de ingreso son orientativos y la parte variable puede ser cero."
        ),
    ),
    # ------------------------------------------------------------------ 19
    dict(
        slug="distribuidor-y-mayorista",
        emoji="📦",
        titulo="Distribuidor, mayorista y agente de compras",
        familia="Intermediación y canales",
        resumen=(
            "Quien compra, almacena y revende, o consigue productos por cuenta de un comprador: "
            "distribuidor, mayorista, corredor de productos, agente de compras y representante de "
            "fabricantes. Gana por margen y por rotación, y su riesgo es el inventario, el crédito y la "
            "dependencia de un fabricante."
        ),
        nivel="Intermedio; se llega desde ventas, compras o logística con conocimiento de una categoría",
        foco="Selección de proveedores, margen y rotación, condiciones comerciales, canal y cumplimiento",
        credencial="Una selección comparada de proveedores y un análisis de margen y rotación por línea y por canal",
        que_es=[
            "El distribuidor compra al fabricante y vende al comercio o al consumidor; el mayorista hace lo "
            "mismo a mayor escala; el corredor de productos conecta oferta y demanda sin tomar propiedad; el "
            "agente de compras busca y negocia por cuenta de un comprador; el representante de fabricantes "
            "vende por cuenta de uno o varios productores. Cambian el riesgo de inventario, el modelo de "
            "ingreso y el grado de control sobre la relación con el cliente final.",
            "Su economía se parece más a la de un operador logístico-comercial que a la de un vendedor. Un "
            "margen bruto de 18 % con 6 rotaciones al año deja más que uno de 30 % con una rotación; un "
            "plazo de cobro de 75 días con proveedor que exige pago a 30 obliga a financiar la diferencia. "
            "Por eso el rol exige comprender capital de trabajo, merma y costo de servir, no sólo "
            "negociar precios.",
            "Hay una tensión estructural con el fabricante: éste quiere control de precio, marca y "
            "territorio; el distribuidor quiere libertad y exclusividad. La relación se sostiene con "
            "contratos de distribución, consignación o franquicia bien comprendidos, y con evidencia "
            "de desempeño por canal. La especialización de intermediación del programa dedica una clase y "
            "dos laboratorios a esta arquitectura.",
        ],
        dia=[
            "**Planificación de compras:** cuánto pedir, cuándo y a qué proveedor, balanceando precio por "
            "volumen contra capital inmovilizado y riesgo de obsolescencia.",
            "**Negociación con fabricantes y proveedores:** condiciones de pago, descuentos por volumen, "
            "devoluciones, exclusividad y apoyo de marketing.",
            "**Gestión de cartera de clientes:** segmentación por tamaño, crédito concedido y margen real "
            "tras descuentos y fletes.",
            "**Análisis de rotación y margen por línea:** qué productos inmovilizan caja y cuáles "
            "sostienen el negocio.",
            "**Revisión de canal:** qué clientes compran directo, cuáles por marketplace y dónde el "
            "fabricante compite con el propio distribuidor.",
        ],
        tecnico=[
            "**Selección comparada de proveedores.** Precio, calidad, plazo, solvencia, soporte y riesgo "
            "de dependencia en una matriz ponderada con criterios explícitos.",
            "**Margen y rotación.** Margen bruto y de contribución, rotación de inventario, GMROI y "
            "capital de trabajo; la rentabilidad se decide con la combinación.",
            "**Contratos de distribución, consignación y franquicia.** Exclusividad, territorio, precios "
            "sugeridos, devoluciones, propiedad del inventario y término de la relación.",
            "**Economía de canales.** Quién captura qué parte del precio final y qué pasa con el margen "
            "si el fabricante vende directo.",
            "**Negociación con compras.** Preparar intereses, alternativas y concesiones; entender la "
            "posición de quien compra en el otro lado.",
            "**Gestión de crédito y cobranza.** Límite por cliente, plazo, garantías y reconocimiento "
            "temprano de deterioro de cartera.",
        ],
        herramientas=(
            "ERP / inventario: Odoo, SAP Business One, Defontana u hoja estructurada\n"
            "Análisis:         hoja o BI para margen, rotación y ABC por línea\n"
            "Proveedores:      matriz comparada con puntaje y riesgo de dependencia\n"
            "CRM:              pipeline de clientes y de proveedores nuevos\n"
            "Logística:        seguimiento de pedidos, lead time y fill rate"
        ),
        blandas=[
            "**Negociar sin romper la relación.** El proveedor de hoy puede ser el único de mañana.",
            "**Frialdad con el inventario.** Mantener producto que no rota por cariño comercial es una "
            "decisión financiera costosa.",
            "**Honestidad sobre el origen y la calidad.** Lo que prometes al cliente respecto de un "
            "producto lo respalda la ley de consumo, no sólo tu reputación.",
            "**Pensar en términos de caja.** Ganar margen y quedarse sin liquidez es una forma habitual de "
            "quebrar.",
        ],
        ruta=[
            ("01", "el sistema comercial y el lugar del canal dentro del modelo de ingresos"),
            ("03", "benchmarking y competencia para elegir categoría, proveedor y precio de reventa"),
            ("07", "pricing y descuentos: sostener el margen del canal sin destruir valor"),
            ("10", "negociación con fabricantes, proveedores y áreas de compras"),
            ("15", "marketplaces, fulfillment y economía del comercio digital como canal adicional"),
            ("22", "**el núcleo**: canales directos e indirectos y economía de canales"),
            ("16", "CRM y cuotas por territorio para gestionar clientes y revendedores"),
        ],
        clases=[
            ("22", "07", "Canales directos e indirectos: quién hace qué y quién captura el margen"),
            ("22", "08", "Economía de canales: margen por nivel y efecto de saltarse al intermediario"),
            ("07", "11", "Descuentos sin destruir valor: condiciones comerciales con contrapartida"),
            ("10", "10", "Negociar con compras: preparar al comprador profesional del otro lado"),
            ("10", "09", "Términos y condiciones: lo que firmas con fabricantes y clientes"),
            ("15", "11", "Marketplaces: cuándo suman alcance y cuándo canibalizan el canal propio"),
            ("15", "06", "Fulfillment: el costo de servir que el margen debe cubrir"),
            ("03", "09", "Benchmarking competitivo: referencia de precio y de condiciones de la categoría"),
        ],
        labs=["22", "10", "15"],
        espec_clases=[
            ("01", "ubicar al distribuidor, al corredor y al agente de compras en el mapa"),
            ("04", "distribución, mayoreo, consignación, franquicia y licenciamiento"),
            ("05", "marketplaces, referidos y afiliación como canales"),
            ("06", "márgenes e intermediación frente a comisiones y honorarios"),
            ("07", "rentabilidad por cliente y por canal, con reversión"),
            ("08", "selección de proveedores, propuestas y CRM"),
        ],
        espec_labs=[
            ("03", "análisis de rentabilidad de una representación"),
            ("04", "CRM de intermediación comercial"),
            ("05", "selección comparada de proveedores"),
        ],
        artefactos=[
            "Selección comparada de proveedores (laboratorio 05 de la especialización de intermediación) con matriz ponderada y análisis de riesgo",
            "Análisis de margen y rotación por línea y por canal, con cálculo de capital de trabajo",
            "Plan de canal: qué se vende directo, a través de revendedores y por marketplace, con reglas de conflicto",
            "Carpeta de negociación con un fabricante: intereses, alternativas, concesiones y términos clave",
        ],
        credenciales=[
            "**La experiencia en compras, logística o ventas de categoría pesa más que cualquier "
            "certificado.** Los fabricantes exigen historial de pago y de ventas.",
            "**Portafolio** — una selección comparada de proveedores y un análisis de margen y rotación "
            "con cifras reproducibles demuestran criterio de canal.",
            "**Formación complementaria** — contabilidad de costos y logística son útiles y están fuera "
            "del programa; consúltalas en programas hermanos o formación específica.",
        ],
        progresion=(
            "Ejecutivo de compras o ventas de categoría → **jefe de canal o de abastecimiento** → "
            "gerente de distribución → dueño o socio de la empresa distribuidora. Puede cruzarse con "
            "[comercio internacional](comercio-internacional.md) para importar, o con "
            "[alianzas y partnerships](alianzas-y-partnerships.md) si gestionas redes de revendedores."
        ),
        salario=SALARIO_CANAL,
        mitos=[
            ("«Un margen alto es un buen negocio.»",
             "Sin rotación, el margen alto inmoviliza caja; la rentabilidad del distribuidor se mide por "
             "margen multiplicado por rotación, y por el capital que exige financiar."),
            ("«El exclusivo garantiza ventas.»",
             "La exclusividad da territorio, no demanda; con volúmenes mínimos incumplibles se convierte en "
             "una obligación que pagas aunque no vendas."),
            ("«El fabricante nunca venderá directo.»",
             "Muchos lo hacen cuando el canal es lo bastante grande; depender de un solo fabricante sin "
             "plan alternativo es el riesgo estructural del negocio."),
            ("«El crédito al cliente es una herramienta comercial inocua.»",
             "Cada día de plazo concedido se financia con tu caja o con deuda; sin límites y seguimiento, "
             "ventas altas pueden coexistir con insolvencia."),
        ],
        honestidad=(
            "El programa enseña método de selección, economía de canales y negociación. No entrega las "
            "relaciones con fabricantes, el capital de trabajo ni el conocimiento fino de una categoría "
            "que sólo da el tiempo en ella. La parte de contabilidad de costos, logística y legislación de "
            "cada producto está fuera de su alcance y debe contrastarse con fuentes especializadas."
        ),
    ),
    # ------------------------------------------------------------------ 20
    dict(
        slug="comercio-internacional",
        emoji="🌎",
        titulo="Agente de comercio internacional y representante de proveedores extranjeros",
        familia="Intermediación y canales",
        resumen=(
            "Quien acerca compradores y vendedores de países distintos o representa en su mercado a un "
            "proveedor extranjero. Su ventaja es el conocimiento del mercado local, el idioma y la "
            "capacidad de ordenar riesgos de contrato, pago, transporte y cumplimiento que el proveedor no "
            "ve desde lejos."
        ),
        nivel="Intermedio a avanzado; se llega desde comercio, logística o ventas con experiencia internacional",
        foco="Prospección internacional, contrato de representación, riesgos de entrega y pago, y cumplimiento transfronterizo",
        credencial="Un proyecto de representación comercial internacional con selección de mercado, contrato y plan de entrada",
        que_es=[
            "El agente de comercio internacional abre y sostiene la relación entre un proveedor de un "
            "país y compradores de otro. Puede representar a un fabricante extranjero en Chile, "
            "buscar compradores en el exterior para un exportador local o actuar como consultor de entrada. "
            "No es lo mismo que el agente aduanero ni que el operador logístico: esas profesiones tienen "
            "habilitación y responsabilidades propias que el programa no sustituye.",
            "El oficio exige ordenar tres riesgos que en comercio nacional se esconden: el contrato "
            "(ley aplicable, jurisdicción, idioma, exclusividad), la entrega (quién asume el riesgo en cada "
            "tramo, lo que ordenan los Incoterms) y el pago (cartas de crédito, anticipos, cobranza "
            "documentaria). Un error en cualquiera puede borrar la comisión de varias operaciones.",
            "Además hay cumplimiento: sanciones, controles de exportación, anticorrupción, protección de "
            "datos en distintos regímenes y reglas de origen y arancel que cambian. La especialización de "
            "intermediación del programa trata el marco con la prudencia de referir al texto vigente y al "
            "especialista, y lo lleva a un laboratorio de representación internacional.",
        ],
        dia=[
            "**Investigación de mercado:** dimensionar demanda, competencia, canales y requisitos "
            "regulatorios del mercado destino antes de proponer una representación.",
            "**Prospección internacional:** construir listas lícitas de compradores o importadores, y "
            "adaptar la propuesta a normas culturales de negociación.",
            "**Coordinación contractual:** alinear al proveedor, al comprador y a los operadores logísticos "
            "sobre términos de entrega, pago y responsabilidad.",
            "**Seguimiento de la operación:** documentos, plazos, incidencias de transporte y conciliación de "
            "la comisión con el proveedor extranjero.",
            "**Reporte al representado:** inteligencia de mercado, forecast y recomendaciones de ajuste de "
            "precio, producto o canal.",
        ],
        tecnico=[
            "**Selección de mercado y entrada.** Tamaño, accesibilidad, competencia y barreras; priorizar "
            "con criterios y no por afinidad.",
            "**Incoterms y reparto de riesgos.** Qué tramos del transporte y qué costos asume cada parte; "
            "no se usan como etiqueta, se leen como contrato.",
            "**Contrato de representación internacional.** Ley aplicable, exclusividad, territorio, "
            "indemnización al término y solución de controversias.",
            "**Medios de pago internacionales.** Anticipo, carta de crédito, cobranza documentaria y "
            "cuenta abierta con sus riesgos; el agente no los maneja, los comprende.",
            "**Negociación intercultural.** Estilos de decisión, jerarquías, tiempos y señales de "
            "confianza distintas según la región.",
            "**Cumplimiento transfronterizo.** Sanciones, anticorrupción, datos personales y reglas de "
            "origen; saber cuándo consultar al especialista.",
        ],
        herramientas=(
            "Inteligencia:     bases de comercio exterior, ficheros de aduanas, ferias y cámaras\n"
            "CRM:              pipeline por país, con idioma y huso horario\n"
            "Contratos:        modelos de agencia y distribución internacional con asesoría legal\n"
            "Logística:        cotizaciones de flete y seguros comparadas\n"
            "Comunicación:     videollamada, traducción profesional y revisión por nativo"
        ),
        blandas=[
            "**Humildad cultural.** Lo que funciona en un mercado puede ofender en otro; preguntar antes "
            "de suponer.",
            "**Paciencia con ciclos largos.** Una primera operación internacional puede tardar meses.",
            "**Rigor documental.** Un error en una factura, un certificado o un plazo detiene un embarque.",
            "**Integridad bajo presión.** El comercio exterior ofrece atajos; el agente que acepta uno "
            "puede perder la relación y exponerse a sanciones.",
        ],
        ruta=[
            ("01", "el sistema comercial y los modelos B2B, B2C y B2G que cambian al cruzar fronteras"),
            ("03", "investigación de mercado, TAM-SAM-SOM y análisis de competencia para elegir destino"),
            ("07", "precio de entrada y márgenes por tramo de la cadena internacional"),
            ("10", "negociación, incluida la negociación intercultural"),
            ("11", "prospección de importadores y compradores con base lícita"),
            ("22", "**el núcleo**: entrada a un mercado, expansión geográfica e internacionalización"),
            ("24", "cumplimiento normativo y su aplicación a una actividad con elementos extranjeros"),
        ],
        clases=[
            ("22", "10", "Expansión geográfica: cómo priorizar y secuenciar mercados"),
            ("22", "12", "Internacionalización: modelos de entrada y riesgos de cada uno"),
            ("22", "02", "Entrada a un mercado: decisiones previas a la primera venta"),
            ("10", "12", "Negociación intercultural: estilos de decisión y señales distintas"),
            ("03", "08", "TAM, SAM y SOM: dimensionar el mercado destino con supuestos explícitos"),
            ("11", "03", "Investigación de prospectos: quién compra, quién decide y por qué"),
            ("10", "09", "Términos y condiciones: el contrato que ordena entrega y pago"),
            ("24", "12", "Cumplimiento normativo: datos y consumidor cuando hay elementos extranjeros"),
        ],
        labs=["22", "10", "11"],
        espec_clases=[
            ("01", "ubicar el agente de comercio internacional dentro del mapa de profesiones"),
            ("02", "qué puede hacer un intermediario sin habilitación y dónde empieza la actividad regulada"),
            ("03", "contrato de agencia y comisión mercantil como base de la representación"),
            ("06", "comisión, retainer y success fee en operaciones internacionales"),
            ("09", "comercio internacional y representación de proveedores extranjeros"),
            ("12", "ética, datos, conflicto de interés y reclamaciones"),
        ],
        espec_labs=[
            ("02", "sistema de comisiones reproducible"),
            ("03", "análisis de rentabilidad de una representación"),
            ("08", "proyecto de representación comercial internacional"),
        ],
        artefactos=[
            "Proyecto de representación comercial internacional (laboratorio 08 de la especialización de intermediación) con selección de mercado y plan de entrada",
            "Matriz de reparto de riesgos por Incoterm y medio de pago para una operación simulada",
            "Contrato de representación internacional anotado, con cláusulas críticas marcadas y preguntas para el abogado",
            "Informe de mercado destino con TAM-SAM-SOM, competencia, canal y requisitos de acceso",
        ],
        credenciales=[
            "**La habilitación de los operadores aduaneros y logísticos es distinta y no la entrega este "
            "programa.** Quien actúa como agente de aduana o transportista responde por requisitos "
            "propios.",
            "**Idiomas y experiencia en el mercado destino** pesan más que cualquier certificado; el "
            "inglés profesional es el mínimo, y el idioma del mercado, una ventaja decisiva.",
            "**Portafolio** — un proyecto de representación internacional con contrato anotado y "
            "análisis de riesgos acredita criterio de entrada.",
        ],
        progresion=(
            "Asistente de comercio exterior o ejecutivo con cartera → **agente o representante** de uno "
            "o varios proveedores → director de desarrollo de mercados o socio de una comercializadora "
            "internacional. Puede combinarse con [distribución](distribuidor-y-mayorista.md) para "
            "importar y revender, o con [alianzas](alianzas-y-partnerships.md) para canales regionales."
        ),
        salario=SALARIO_CANAL,
        mitos=[
            ("«Basta con un buen producto y un contacto en el país.»",
             "Un contacto no sustituye un contrato de representación, un cálculo de márgenes por tramo y "
             "un plan de cumplimiento; sin ellos, la primera disputa se pierde."),
            ("«Los Incoterms son sólo siglas de transporte.»",
             "Reparten costos y riesgos entre comprador y vendedor; usarlos mal convierte una operación "
             "rentable en una pérdida por un siniestro que nadie había asignado."),
            ("«Lo que es legal en mi país sirve en el otro.»",
             "Cada jurisdicción tiene reglas propias de contrato, consumidor, datos y competencia; "
             "contrastar el texto vigente y consultar al especialista es parte del oficio."),
            ("«El comercio exterior es una forma de ingreso rápido.»",
             "Las primeras operaciones tardan meses, exigen capital y rara vez cierran en el primer "
             "intento; sostener el proceso requiere reservas y paciencia."),
        ],
        honestidad=(
            "El programa entrega método de investigación, negociación y estructura de representación. No "
            "habilita para actuar como agente de aduana, transportista, corredor regulado ni asesor "
            "jurídico, no sustituye el análisis de un especialista aduanero o tributario y no mantiene "
            "al día los aranceles ni las sanciones, que cambian. Contrasta siempre el texto vigente."
        ),
    ),
    # ------------------------------------------------------------------ 21
    dict(
        slug="productos-financieros-y-bancarios",
        emoji="🏦",
        titulo="Ejecutivo de productos bancarios, comercializador de seguros y distribución de productos financieros",
        familia="Intermediación y canales",
        resumen=(
            "Quien comercializa cuentas, créditos, tarjetas, seguros, servicios de pago o soluciones de "
            "inversión dentro de un marco regulado. Aquí la venta compite con el deber de informar con "
            "claridad: costos, riesgos, restricciones y condiciones, sin confundir venta con asesoría "
            "autorizada."
        ),
        nivel="Entrada a intermedio; la actividad suele exigir autorización, registro o formación específica del regulador",
        foco="Comunicación clara de costos y riesgos, venta consultiva dentro de límites, incentivos sanos y cumplimiento",
        credencial="Un plan de ventas de productos bancarios y un caso de rechazo responsable de una venta",
        que_es=[
            "El ejecutivo de productos bancarios, el comercializador de seguros y el especialista en "
            "distribución de productos financieros llevan al cliente a contratar un producto que no "
            "entiende del todo. Su obligación es hacerlo comprensible: cuánto cuesta realmente, qué riesgos "
            "asume el cliente, qué restricciones tiene y qué ocurre si algo sale mal. La técnica de venta "
            "ayuda a ordenar la conversación; no autoriza a decidir por el cliente.",
            "El límite que más importa es el que separa vender de asesorar. En muchos marcos "
            "regulatorios la asesoría de inversión, la corretaje de seguros y la intermediación de valores "
            "son actividades con autorización, registro y deberes propios. En Chile esto involucra, entre "
            "otras, la regulación de corredores de seguros, de mercado de valores y de entidades "
            "fintec; el programa trata esas normas como restricción de diseño y manda a contrastar el "
            "texto vigente. Quien vende sin la habilitación correspondiente se expone y expone al cliente.",
            "El incentivo es el otro riesgo estructural. Metas de colocación agresivas y comisiones "
            "mal diseñadas produjeron en casos documentados la apertura de cuentas no autorizadas y ventas "
            "contrarias al interés del cliente. La especialización de intermediación del programa dedica "
            "tres clases y tres laboratorios a este sector y a su ética.",
        ],
        dia=[
            "**Perfil del cliente:** entender situación, necesidad y capacidad antes de ofrecer, y "
            "registrar la evidencia de esa conversación.",
            "**Explicación del producto:** costos totales, tasas, comisiones, plazos, restricciones y "
            "riesgos, en lenguaje claro y con ejemplos numéricos.",
            "**Decisión de rechazar una venta:** reconocer cuándo el producto no calza con el cliente y "
            "decirlo, aun con meta pendiente.",
            "**Registro y cumplimiento:** consentimientos, firma, protección de datos y documentos "
            "obligatorios de cada producto.",
            "**Posventa y reclamos:** seguimiento tras la contratación y respuesta a reclamaciones con "
            "plazo y evidencia.",
        ],
        tecnico=[
            "**Comunicación clara de costos, riesgos y condiciones.** Costo total, tasa efectiva, "
            "comisiones, penalizaciones y supuestos; el cliente debe poder reproducir la cifra.",
            "**Venta consultiva financiera dentro de límites.** Preguntar, diagnosticar, explicar; no "
            "recomendar inversión sin la habilitación que lo permite.",
            "**Mapa regulatorio.** Quién puede vender qué y bajo qué autorización: banca, seguros, "
            "valores, medios de pago y fintec; cuándo se requiere registro o licencia.",
            "**Incentivos y conflicto de interés.** Detectar comisiones que empujan contra el cliente y "
            "declararlas cuando corresponde.",
            "**Protección de datos y del consumidor.** Consentimiento, finalidad, información precontractual "
            "y derecho de retracto cuando aplique.",
            "**Teoría financiera.** Interés, riesgo, rentabilidad y diversificación: se refieren al programa "
            "hermano de finanzas y banca; este programa no los reemplaza.",
        ],
        herramientas=(
            "CRM / core:       sistema de la institución con registro de contacto y consentimiento\n"
            "Simuladores:      calculadora de costo total y de escenarios, con supuestos visibles\n"
            "Guiones:          estructura de conversación con preguntas de diagnóstico\n"
            "Cumplimiento:     checklist de información precontractual y de conflicto de interés\n"
            "Posventa:         registro de reclamos con plazos y responsable"
        ),
        blandas=[
            "**Decir que no.** Rechazar una venta inadecuada es parte del oficio, no una falla.",
            "**Claridad sin tecnicismo.** Explicar una tasa o un deducible de modo que el cliente pueda "
            "repetirlo.",
            "**Resistir la presión de meta.** Mantener el criterio cuando la presión interna empuja hacia "
            "el volumen.",
            "**Honestidad sobre los límites propios.** Saber cuándo derivar a un asesor autorizado.",
        ],
        ruta=[
            ("01", "el sistema comercial y la ética comercial como condición de confianza"),
            ("02", "riesgo percibido, sesgos y confianza: cómo decide quien contrata un producto complejo"),
            ("08", "proceso comercial, discovery y manejo de objeciones sin presión indebida"),
            ("09", "venta consultiva aplicada a productos de decisión compleja"),
            ("18", "posventa, retención y reclamos como parte del ciclo de la venta"),
            ("23", "ética y cultura comercial, compensación e incentivos sanos"),
            ("24", "cumplimiento normativo: consumidor, datos y publicidad en Chile"),
        ],
        clases=[
            ("01", "13", "Ética comercial y confianza: el límite entre persuadir y manipular"),
            ("02", "10", "Riesgo percibido y confianza: lo que el cliente teme al contratar"),
            ("02", "09", "Sesgos cognitivos y decisiones: cómo no explotarlos contra el cliente"),
            ("08", "09", "Manejo de objeciones: responder sin presionar"),
            ("09", "01", "Venta consultiva: diagnosticar antes de ofrecer"),
            ("11", "02", "Construcción ética de listas: base de licitud para contactar a clientes"),
            ("23", "05", "Compensación e incentivos: diseños que empujan contra el cliente"),
            ("24", "12", "Cumplimiento normativo en Chile: consumidor y datos en servicios financieros"),
        ],
        labs=["09", "18", "24"],
        espec_clases=[
            ("01", "ubicar al ejecutivo de productos bancarios y al comercializador de seguros"),
            ("02", "distinguir recomendar, promover, negociar e intermediar de forma regulada"),
            ("06", "comisiones e incentivos: cómo se pagan y qué sesgos crean"),
            ("10", "productos financieros y bancarios: comunicación clara de costos y riesgos"),
            ("11", "venta consultiva financiera y límites con la asesoría autorizada"),
            ("12", "conflicto de interés, protección de datos, posventa y reclamaciones"),
        ],
        espec_labs=[
            ("06", "plan de ventas de productos bancarios"),
            ("07", "simulador de venta consultiva financiera"),
            ("10", "caso de conflicto de interés y rechazo responsable de una venta"),
        ],
        artefactos=[
            "Plan de ventas de productos bancarios (laboratorio 06 de la especialización de intermediación) con costos, riesgos y condiciones comunicados",
            "Guion de venta consultiva financiera con preguntas de diagnóstico y puntos de derivación a un asesor autorizado",
            "Caso de conflicto de interés y rechazo responsable de una venta, con evidencia y decisión fundamentada",
            "Mapa de actividades comerciales y reguladas del sector con la autorización que exige cada una (contrastada con el texto vigente)",
        ],
        credenciales=[
            "**Autorización o registro del regulador.** Vender seguros, valores o ciertos servicios "
            "financieros exige habilitación, formación o registro específicos; el programa no los otorga ni "
            "los reemplaza. Verifica requisitos vigentes ante el regulador de tu jurisdicción.",
            "**Certificaciones del sector** — cuando existen, son del regulador, de la asociación gremial "
            "o de la institución; contrástalas con la fuente oficial.",
            "**Portafolio** — un plan de ventas con comunicación clara de costos y un caso de rechazo "
            "responsable de una venta muestran criterio, aunque no habilitan para ejercer.",
        ],
        progresion=(
            "Ejecutivo de atención o de ventas → **ejecutivo de productos o corredor** con "
            "autorización → jefe de canal o de producto → cargo de cumplimiento o producto en la "
            "institución. Se vincula con [ejecutivo comercial](ejecutivo-comercial.md) para cuentas "
            "empresariales y con [alianzas](alianzas-y-partnerships.md) para distribución por terceros."
        ),
        salario=SALARIO_FINANCIERO,
        mitos=[
            ("«Si el cliente firma, la venta es válida.»",
             "La firma no sana una información insuficiente; costos ocultos o riesgos omitidos pueden "
             "anular la venta y generar sanciones y reclamos."),
            ("«Vender un producto financiero es lo mismo que asesorar.»",
             "Asesorar es una actividad regulada con deberes propios y puede exigir autorización; "
             "presentar una venta como asesoría independiente es engañoso."),
            ("«Si cumplo la meta, hice bien mi trabajo.»",
             "Una meta alcanzada mediante ventas inadecuadas destruye valor del cliente y expone a la "
             "institución; los casos documentados de incentivos mal diseñados muestran el costo."),
            ("«La comisión es un detalle que no hace falta mencionar.»",
             "Ocultar o minimizar una comisión que afecta la recomendación es un conflicto de interés; "
             "declararla cuando corresponde es parte del trato honesto."),
        ],
        honestidad=(
            "Este programa enseña técnica de venta, comunicación clara y ética comercial aplicadas al "
            "sector financiero. **No habilita a asesorar, corretar seguros, intermediar valores ni "
            "ejercer ninguna actividad regulada**: esas autorizaciones las otorga el regulador y se "
            "contrastan con la norma vigente. La teoría financiera se estudia en el programa hermano de "
            "finanzas y banca. No sustituye asesoría legal ni de cumplimiento."
        ),
    ),
    # ------------------------------------------------------------------ 22
    dict(
        slug="alianzas-y-partnerships",
        emoji="🔗",
        titulo="Especialista en alianzas, partnerships y canales de fabricantes",
        familia="Intermediación y canales",
        resumen=(
            "Quien construye y gestiona la relación con socios que venden, integran o recomiendan la "
            "oferta de la empresa: revendedores, integradores, afiliados, marketplaces y canales de "
            "fabricantes. Su producto es un canal que genera ingresos incrementales sin canibalizar la "
            "venta directa."
        ),
        nivel="Intermedio a avanzado; se llega desde ventas, desarrollo de negocios o producto",
        foco="Diseño de programas de socios, economía del canal, conflicto de canal, incentivos y medición",
        credencial="Una evaluación de canales con economía por socio y un programa de alianzas con reglas de conflicto",
        que_es=[
            "El especialista en alianzas existe porque muchas empresas no pueden llegar solas a "
            "todos los mercados. Un socio aporta acceso a clientes, credibilidad, capacidad de integración "
            "o cobertura geográfica; a cambio recibe margen, comisión o un beneficio estratégico. El "
            "trabajo es elegir socios con encaje real, diseñar el trato, activarlos y medir lo que "
            "aportan. Un canal que existe en el organigrama pero no vende es un costo, no una alianza.",
            "El problema característico es el conflicto de canal. Si el fabricante vende directo al "
            "mismo cliente que atiende el distribuidor, el socio deja de invertir. Si el programa de "
            "incentivos paga por registrar leads y no por cerrar, se llena de oportunidades falsas. Si "
            "las reglas de asignación son ambiguas, dos socios compiten por la misma cuenta y "
            "ninguno confía. Resolver esto antes de lanzar es la parte difícil del rol.",
            "Hay variantes muy distintas: programas de revendedores, alianzas tecnológicas e "
            "integraciones, referidos y afiliación, co-marketing, marketplaces y canales de fabricantes. "
            "La especialización de intermediación del programa los clasifica, los vincula con la "
            "economía por canal y los lleva a un laboratorio de rentabilidad.",
        ],
        dia=[
            "**Selección de socios:** identificar quién tiene acceso a tu cliente ideal y por qué le "
            "convendría vender o recomendar tu oferta.",
            "**Diseño del trato:** margen, comisión, reglas de registro de oportunidades, exclusividad y "
            "apoyo de marketing, con criterios de salida.",
            "**Activación y habilitación:** capacitación, materiales y primeras ventas conjuntas; la "
            "mayoría de los socios no vende sin acompañamiento inicial.",
            "**Gestión de conflicto de canal:** arbitrar quién atiende una cuenta con reglas "
            "escritas antes de que el conflicto exista.",
            "**Medición:** ingreso por socio, tiempo hasta primera venta, tasa de activos y rentabilidad "
            "tras incentivos y soporte.",
        ],
        tecnico=[
            "**Economía de canales.** Margen por nivel, costo de soporte y efecto sobre el precio final; "
            "saber cuándo un canal destruye valor.",
            "**Diseño del programa de socios.** Niveles, requisitos, beneficios, reglas de registro de "
            "oportunidades y criterios de baja.",
            "**Conflicto de canal.** Reglas de asignación, protección de oportunidades y límites a la "
            "venta directa.",
            "**Estructuras de incentivo.** Comisión, margen, bonificación por objetivo, MDF y "
            "co-marketing; los efectos perversos de cada uno.",
            "**Medición de socios.** Ingreso incremental, tasa de activación y rentabilidad por canal, "
            "separando lo que habría ocurrido de todos modos.",
            "**Contratos de partnership.** Alcance, propiedad intelectual, datos compartidos y "
            "término; se entienden como restricción y se revisan con abogado.",
        ],
        herramientas=(
            "PRM / CRM:        registro de oportunidades de socio y asignación\n"
            "Portal de socios: materiales, certificaciones y estado de la relación\n"
            "Analítica:        ingreso incremental y rentabilidad por socio\n"
            "Contratos:        plantilla de acuerdo de canal con revisión legal\n"
            "Comunicación:     QBR con cada socio estratégico"
        ),
        blandas=[
            "**Pensar en la economía del otro.** Un socio sólo vende si le conviene a él, no a ti.",
            "**Firmeza con las reglas.** Cambiar las reglas de canal a mitad de año destruye la "
            "confianza de todos los socios.",
            "**Diplomacia interna.** Alinear ventas directas, producto y marketing con el canal sin "
            "que cada área proteja su territorio.",
            "**Paciencia con los ciclos.** Un socio nuevo suele tardar trimestres en producir; "
            "medir demasiado pronto lleva a abandonar canales viables.",
        ],
        ruta=[
            ("01", "el sistema comercial y el lugar del canal dentro del modelo de ingresos"),
            ("05", "oferta y propuesta de valor: qué se entrega al socio y qué se queda en la empresa"),
            ("09", "venta consultiva compleja, ahora en alianzas con múltiples decisores"),
            ("16", "CRM, cuotas y territorios aplicados a socios y a oportunidades compartidas"),
            ("18", "advocacy, referidos y expansión que alimentan el canal"),
            ("22", "**el núcleo**: crecimiento liderado por socios, canales directos e indirectos y su economía"),
            ("23", "compensación e incentivos, y organización comercial con canal"),
        ],
        clases=[
            ("22", "06", "Crecimiento liderado por socios: cuándo la alianza es la estrategia"),
            ("22", "07", "Canales directos e indirectos: qué se delega y qué no"),
            ("22", "08", "Economía de canales: quién captura qué parte del precio"),
            ("22", "13", "Métricas de go-to-market: medir socios sin autoengaño"),
            ("11", "08", "Referidos: reglas y riesgos de un programa de recomendación"),
            ("18", "12", "Advocacy y referidos: clientes que se convierten en canal"),
            ("05", "06", "Diseño de ofertas: la oferta que un socio puede vender sin ti"),
            ("23", "05", "Compensación e incentivos: no pagar por el comportamiento equivocado"),
        ],
        labs=["22", "16", "18"],
        espec_clases=[
            ("01", "mapa de profesiones: dónde cae el especialista en alianzas"),
            ("04", "distribución, consignación, franquicia y licenciamiento"),
            ("05", "marketplaces, referidos, afiliación e intermediación tecnológica"),
            ("06", "comisiones, márgenes y honorarios del canal"),
            ("07", "rentabilidad por canal, reversión y recurrencia"),
            ("12", "ética, conflicto de interés y datos compartidos con socios"),
        ],
        espec_labs=[
            ("03", "análisis de rentabilidad de una representación"),
            ("05", "selección comparada de proveedores"),
            ("09", "caso de intermediación tecnológica"),
        ],
        artefactos=[
            "Evaluación de canales con economía por socio (laboratorio 03 de la especialización de intermediación) y decisión de continuar o dar de baja",
            "Programa de alianzas con niveles, reglas de registro de oportunidades y reglas de conflicto de canal",
            "Caso de intermediación tecnológica (laboratorio 09) con modelo de ingreso del canal y riesgos",
            "Tablero de salud del canal: socios activos, tiempo hasta primera venta e ingreso incremental",
        ],
        credenciales=[
            "**No existe una certificación dominante.** Algunos fabricantes certifican a sus socios en sus "
            "propias plataformas, pero lo que el mercado valora es el historial de canales que generaron "
            "ingresos incrementales.",
            "**Portafolio** — una evaluación de canales con economía por socio y un programa con reglas "
            "de conflicto demuestran criterio de diseño.",
        ],
        progresion=(
            "Analista o ejecutivo de canal → **gerente de alianzas** → director de canales y "
            "ecosistema → [head of GTM](head-of-gtm.md) o [CRO](cro.md). Se cruza con "
            "[distribución](distribuidor-y-mayorista.md) si gestionas redes de revendedores y con "
            "[comercio internacional](comercio-internacional.md) si los socios son regionales."
        ),
        salario=SALARIO_CANAL,
        mitos=[
            ("«Más socios significa más ventas.»",
             "Una red grande de socios inactivos cuesta soporte y diluye la marca; el éxito se mide por "
             "ingreso incremental por socio activo, no por número de firmantes."),
            ("«Un canal reemplaza al equipo directo.»",
             "El canal complementa; sin cobertura directa de las cuentas clave y sin reglas de "
             "conflicto, el programa pierde el apoyo de los socios y de ventas."),
            ("«El incentivo mayor trae mejores socios.»",
             "Un incentivo alto atrae a oportunistas y mueve el comportamiento hacia lo que se paga, "
             "no hacia lo que importa; el diseño pesa más que la cuantía."),
            ("«Una alianza es un acuerdo de intención.»",
             "Sin metas, reglas de registro, soporte y un plan de salida, la alianza no produce "
             "ingresos; es una declaración en un comunicado de prensa."),
        ],
        honestidad=(
            "El programa enseña el diseño de canales, la economía por socio y el criterio para no pagar "
            "por comportamientos equivocados. No entrega las relaciones con grandes fabricantes ni el "
            "poder de negociación que sólo dan una marca consolidada o un volumen. Los contratos de canal y "
            "licenciamiento deben revisarse con un abogado, y los datos compartidos exigen cumplimiento "
            "de protección de datos que el programa trata como restricción, no como asesoría."
        ),
    ),
]
