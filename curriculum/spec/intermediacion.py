# -*- coding: utf-8 -*-
"""Especialización: Intermediación comercial, representación, distribución y venta especializada.

Metadatos, rutas por profesión y niveles de dominio. Las doce clases viven en
`intermediacion_clases.py`; los laboratorios en `intermediacion_labs.py`; los casos de decisión
(sintéticos y reales verificados) en `intermediacion_casos.py`. Todo se genera con
`tools/build_intermediacion.py`.

Los casos sintéticos usan datos de Ruta Andina SpA; ningún hecho de ellos describe una empresa
real. Los tokens `{n:clave}` se sustituyen por la norma chilena enlazada a su texto oficial.
"""

from spec.intermediacion_labs import CIERRES, LAB_EXTRAS, LABS  # noqa: F401
from spec.intermediacion_casos import CASOS  # noqa: F401

ESPECIALIZACION = dict(
    slug="intermediacion-comercial-y-venta-especializada",
    titulo="Intermediación comercial, representación, distribución y venta especializada",
    lema="Quien intermedia vende confianza ajena: la comisión se gana con resultados que el cliente, el representado y la norma pueden verificar.",
    proposito=[
        "El programa ya enseñaba a vender, negociar, prospectar, operar un CRM, diseñar canales y compensar equipos. "
        "Faltaba la competencia que se ejerce cuando la persona **no es dueña** del producto, **no controla** la "
        "operación posterior y **cobra** según lo que logra: representar a un tercero, comercializar su oferta, "
        "intermediar entre dos partes o distribuir productos propios y ajenos. Esta especialización cubre esa brecha "
        "con doce clases, diez laboratorios y ocho casos de decisión, dos de ellos reales y verificados.",
        "Se distinguen seis actos que en la práctica se confunden y que el derecho, la regulación y la ética "
        "tratan de manera distinta: **representar**, **promover**, **recomendar**, **negociar**, **intermediar de forma "
        "regulada** y **ejecutar el contrato**. Quien vende un producto bancario o un seguro, por ejemplo, puede "
        "describir sus características y comparar condiciones, pero no por ello está autorizado a asesorar "
        "financieramente ni a decidir por el cliente.",
        "La remuneración se enseña con ejercicios y código reproducible, porque los incentivos explican más "
        "conductas que los discursos: comisiones fijas, escalonadas, retainers, success fees, renovaciones, "
        "reversiones y rentabilidad por cliente y canal. La IA aparece como apoyo con control humano; no decide "
        "qué se vende, a quién ni con qué promesa. La teoría financiera, jurídica y empresarial profunda se remite a "
        "los programas hermanos y no se reproduce aquí.",
    ],
    anfitrionas=[
        ("[23.02 Roles y responsabilidades](../../part-23-direccion-comercial-cmo-vp-sales-y-cro/class-02-roles-y-responsabilidades.md)", "V", "profesiones comerciales de intermediación y sus diferencias"),
        ("[10.09 Términos y condiciones](../../part-10-negociacion-comercial/class-09-terminos-y-condiciones.md)", "W", "cláusulas de agencia, comisión, exclusividad y terminación"),
        ("[22.07 Canales directos e indirectos](../../part-22-go-to-market-canales-y-expansion/class-07-canales-directos-e-indirectos.md)", "X", "agentes, distribuidores, conflicto de canal y consignación"),
        ("[15.11 Marketplaces](../../part-15-e-commerce-y-marketplaces/class-11-marketplaces.md)", "Y", "referidos, afiliación y plataformas de intermediación"),
        ("[23.05 Compensación e incentivos](../../part-23-direccion-comercial-cmo-vp-sales-y-cro/class-05-compensacion-e-incentivos.md)", "Z", "comisiones, reversión y riesgos de incentivos"),
        ("[22.12 Internacionalización](../../part-22-go-to-market-canales-y-expansion/class-12-internacionalizacion.md)", "AA", "representación y distribución en el exterior"),
        ("[16.07 Forecast](../../part-16-crm-pipeline-y-sales-operations/class-07-forecast.md)", "AB", "forecast y comisiones por intermediario"),
        ("[24.12 Cumplimiento Chile](../../part-24-empresa-real-regulacion-y-capstone/class-12-cumplimiento-chile.md)", "AC", "venta de productos financieros: comunicación clara y límites con la asesoría"),
    ],
    hermanos=[
        ("finance-and-banking-evolution-program", "teoría financiera: tasas, riesgo, instrumentos, banca y seguros; aquí sólo se enseña a comunicarla sin deformarla"),
        ("integral-legal-studies-program", "derecho de contratos, mandato, agencia, consumo y datos personales; aquí sólo se enseña a reconocer cuándo derivar"),
        ("modern-business-creation-program", "creación del negocio, modelo de ingresos y estructura societaria del intermediario o del representado"),
        ("executive-leadership-founder-program", "liderazgo, gobierno de decisiones y cultura de quien dirige una red de representantes"),
        ("commerce-operating-system", "sistema operativo de comercio: catálogo, órdenes, inventario y liquidaciones donde se ejecuta la intermediación"),
        ("lifelong-learning-ecosystem", "plan de aprendizaje continuo y acreditación de las competencias de este itinerario"),
        ("state-of-knowledge-observatory", "vigilancia de cambios regulatorios, tecnológicos y de mercado que obligan a actualizar esta especialización"),
    ],
    entregables=[
        ("Matriz de competencias profesionales", "[docs/MATRIZ-COMPETENCIAS-INTERMEDIACION.md](../../../docs/MATRIZ-COMPETENCIAS-INTERMEDIACION.md)"),
        ("Integración con los programas hermanos", "[docs/INTEGRACION-PROGRAMAS-HERMANOS.md](../../../docs/INTEGRACION-PROGRAMAS-HERMANOS.md)"),
        ("Plan del agente comercial independiente", "[templates/intermediation/agente-comercial-plan.md](../../../templates/intermediation/agente-comercial-plan.md)"),
        ("Lista de verificación de contrato de agencia", "[templates/intermediation/contrato-agencia-checklist.md](../../../templates/intermediation/contrato-agencia-checklist.md)"),
        ("Reglas de comisiones reproducibles", "[templates/intermediation/comisiones-reglas.csv](../../../templates/intermediation/comisiones-reglas.csv)"),
        ("Modelo de datos del CRM de intermediación", "[templates/intermediation/crm-intermediacion-modelo.csv](../../../templates/intermediation/crm-intermediacion-modelo.csv)"),
        ("Matriz de selección comparada de proveedores", "[templates/intermediation/matriz-seleccion-proveedores.csv](../../../templates/intermediation/matriz-seleccion-proveedores.csv)"),
        ("Plan de ventas de productos bancarios", "[templates/intermediation/plan-ventas-bancarias.md](../../../templates/intermediation/plan-ventas-bancarias.md)"),
        ("Ficha de divulgación de producto financiero", "[templates/intermediation/ficha-divulgacion-producto-financiero.md](../../../templates/intermediation/ficha-divulgacion-producto-financiero.md)"),
        ("Registro de conflictos de interés", "[templates/intermediation/registro-conflictos-interes.csv](../../../templates/intermediation/registro-conflictos-interes.csv)"),
        ("Plan de representación internacional", "[templates/intermediation/plan-representacion-internacional.md](../../../templates/intermediation/plan-representacion-internacional.md)"),
        ("Propuesta comercial", "[templates/intermediation/propuesta-comercial.md](../../../templates/intermediation/propuesta-comercial.md)"),
        ("Simuladores reproducibles", "[simulations/intermediacion/](../../../simulations/intermediacion/)"),
        ("Casos de decisión", "[cases/](cases/caso-01-disputa-de-comision-tras-terminar-una-agencia.md)"),
        ("Rutas por profesión y niveles de dominio", "esta página, secciones «Rutas por profesión» y «Niveles de dominio»"),
        ("Evaluación integradora", "[assessment.md](assessment.md)"),
    ],
    limites=[
        "Los casos sintéticos son simulaciones con datos de Ruta Andina; no describen empresas reales ni sirven como asesoría jurídica.",
        "Esta especialización enseña a comunicar y comercializar con claridad; no habilita a asesorar en inversión, seguros o crédito ni reemplaza la autorización que la ley exige a quien lo hace.",
        "Ninguna plantilla de contrato sustituye la revisión de un abogado; la lista de verificación sirve para formular las preguntas correctas.",
        "Las normas citadas se contrastan con su texto vigente antes de aplicarse en una operación real.",
        "Los rangos de comisión y de margen de los ejercicios son didácticos y no describen el mercado.",
    ],
)

ROLES_RUTA = [
    ("Agente comercial / representante comercial", "01 → 02 → 03 → 06 → 07 → 08", "Plan del agente + contrato revisado con la lista de verificación"),
    ("Comisionista e intermediario comercial", "01 → 02 → 03 → 06 → 12", "Reglas de comisiones reproducibles + registro de conflictos de interés"),
    ("Agente de ventas independiente", "01 → 06 → 07 → 08 → 12", "Simulador de agente con rentabilidad por cliente"),
    ("Consultor comercial", "01 → 02 → 06 → 08 → 12", "Propuesta con honorarios, retainer y success fee justificados"),
    ("Distribuidor y mayorista", "04 → 07 → 08 → 09 → 12", "Análisis de márgenes por nivel del canal y plan de consignación"),
    ("Corredor de productos y agente de compras", "04 → 05 → 06 → 08 → 12", "Matriz de selección comparada de proveedores"),
    ("Representante de fabricantes", "03 → 04 → 08 → 09 → 12", "Plan de representación con territorio, exclusividad y metas"),
    ("Agente de comercio internacional", "03 → 09 → 08 → 12", "Plan de representación internacional con costo puesto en destino"),
    ("Ejecutivo comercial / Account Executive", "01 → 02 → 08 → 11 → 12", "Propuesta comercial y forecast ponderado"),
    ("Key Account Manager", "01 → 07 → 08 → 12", "Rentabilidad por cliente y plan de cuenta"),
    ("Business Development Manager", "01 → 05 → 08 → 09 → 12", "Plan de captación con calificación y alianzas"),
    ("Especialista en alianzas y partnerships", "04 → 05 → 03 → 07 → 12", "Esquema de referidos y afiliación con atribución y reversión"),
    ("Ejecutivo de productos bancarios", "02 → 10 → 11 → 12", "Plan de ventas bancarias con fichas de divulgación"),
    ("Comercializador de seguros", "02 → 10 → 11 → 12", "Ficha de divulgación con exclusiones y registro de adecuación"),
    ("Especialista en distribución de productos financieros", "02 → 05 → 10 → 11 → 07 → 12", "Plan de distribución con rentabilidad por canal y conflicto declarado"),
    ("Intermediación de servicios tecnológicos y profesionales", "02 → 05 → 06 → 12", "Caso de intermediación tecnológica resuelto"),
]

NIVELES = [
    ("1 · Fundamentos", "distingue las profesiones y los seis actos de la intermediación y reconoce cuándo se requiere autorización", "clases 01 y 02 con sus preguntas de comprobación y laboratorio 01"),
    ("2 · Aplicación", "revisa un contrato de agencia, distribuye o consigna con criterio y evalúa un marketplace o un esquema de referidos", "clases 03 a 05 y laboratorios 03, 05 y 09 aprobados con la rúbrica"),
    ("3 · Operación", "diseña y liquida comisiones, mide rentabilidad por cliente y canal y opera el CRM del intermediario", "clases 06 a 08, laboratorios 02 y 04 y simuladores ejecutados"),
    ("4 · Sectores y regulación", "comunica productos financieros con costos y riesgos, representa a un proveedor extranjero y deriva lo que es asesoría", "clases 09 a 11 y laboratorios 06, 07 y 08"),
    ("5 · Criterio experto", "gobierna incentivos, rechaza una venta inadecuada con fundamento y defiende un modelo de intermediación completo", "clase 12, laboratorio 10, casos reales y evaluación integradora"),
]
