# -*- coding: utf-8 -*-
"""Clases 04–06 de la especialización de intermediación comercial y venta especializada."""

CLASES_B = [
    dict(
        n="04", slug="distribucion-consignacion-franquicia-y-licenciamiento",
        titulo="Distribución, mayoreo, consignación, franquicia y licenciamiento",
        nivel="2 · Aplicación", anfitriona="22.07", lab="05",
        pregunta="¿Quién debe cumplir cada función entre el fabricante y el cliente final, quién carga con el riesgo de cada una y cuánto margen necesita cada nivel para que el canal funcione?",
        tesis="Un canal de distribución no es una cadena de intermediarios que «empuja» producto: es un reparto de funciones (almacenar, fraccionar, financiar, vender, instalar, dar soporte, asumir riesgo) entre actores que cobran por cada una. Esta clase enseña a decidir qué funciones conviene retener y cuáles delegar, a calcular el margen que cada nivel necesita, y a distinguir figuras que se parecen pero reparten el riesgo de manera distinta: distribución con reventa, consignación, franquicia y licenciamiento. La decisión de canal es una decisión de costos de transacción y de control, no de simpatía comercial, y sus errores se pagan en inventario, en conflicto entre socios y en pérdida de contacto con el cliente.",
        resultados=["comparar venta directa e indirecta con criterios de costo, control, alcance y aprendizaje", "calcular una cascada de márgenes desde el precio de lista hasta el precio del fabricante y su punto de equilibrio de volumen", "distinguir mayoreo, consignación, franquicia y licenciamiento por quién tiene la propiedad, quién asume el riesgo y quién opera", "diagnosticar un conflicto de canal y elegir una regla de convivencia que lo contenga", "estimar el costo financiero y el riesgo de título de un inventario en consignación"],
        def_simple="Un canal es el camino que recorre un producto o servicio hasta quien lo usa, y cada tramo lo recorre alguien que cobra por hacerlo y asume parte del riesgo.",
        def_formal="Canal de distribución es el conjunto de organizaciones interdependientes que participan en el proceso de poner un producto o servicio a disposición de su usuario, entre las cuales se reparten flujos de propiedad física, titularidad, pago, información, promoción y riesgo. Su diseño consiste en asignar cada flujo al actor con menor costo de ejecutarlo, en fijar la remuneración de cada actor de modo que le convenga cumplirlo, y en establecer reglas que contengan el oportunismo y el conflicto entre niveles.",
        conceptos=[
            ("venta directa", "el fabricante o proveedor vende al usuario final con su propio equipo o plataforma y conserva el contacto y el control del precio"),
            ("venta indirecta", "la venta pasa por terceros (distribuidores, mayoristas, revendedores, agentes) que aportan alcance, logística o relación a cambio de margen o comisión"),
            ("mayorista", "intermediario que compra en volumen, mantiene inventario, fracciona y revende a minoristas o instaladores, asumiendo riesgo de inventario y de crédito"),
            ("distribuidor", "reventa en nombre propio bajo contrato con el fabricante, con territorio, metas, condiciones de precio y obligaciones de servicio"),
            ("consignación", "entrega de mercadería a un tercero que la vende por cuenta del dueño; la propiedad no se transfiere hasta la venta"),
            ("franquicia", "licencia de marca, método y sistema operativo a un tercero independiente que opera con inversión propia y paga regalías"),
            ("licenciamiento", "autorización de uso de un activo intangible (software, marca, patente, contenido) bajo condiciones de alcance, plazo y retribución"),
            ("conflicto de canal", "disputa entre actores del mismo proveedor por el mismo cliente, precio o territorio"),
            ("cascada de márgenes", "secuencia de márgenes que cada nivel agrega entre el precio del fabricante y el precio final"),
        ],
        fundamentos=[
            "La pregunta de diseño es qué flujos se mueven y quién los ejecuta mejor. Un producto físico genera al menos seis: el flujo físico (transporte y almacenaje), el de titularidad (quién es dueño en cada momento), el de pago, el de información, el de promoción y el de riesgo. Cada flujo puede asignarse a un actor distinto, y la salud del canal depende de que quien ejecute cada uno reciba una remuneración que cubra su costo. Un fabricante que delega la logística pero se queda con la facturación a cliente final decide cosas muy distintas de uno que vende a un mayorista con crédito a sesenta días. Por eso el primer paso no es elegir socios, sino dibujar los flujos y preguntar, para cada uno, quién carga con el costo y quién con el riesgo.",
            "La elección entre venta directa e indirecta se mide con cuatro variables. El costo por venta: el canal indirecto sustituye el costo fijo de un equipo propio por margen variable. El control: en lo directo se conservan precio, relato y datos del cliente; en lo indirecto se cede parte de ellos. El alcance: un distribuidor con presencia local puede llegar a clientes que el equipo propio tardaría años en visitar. El aprendizaje: lo directo enseña por qué se pierde y se gana, y lo indirecto entrega esa información en forma filtrada, a veces nunca. No hay una respuesta universal; hay una combinación por segmento, y es común vender directo a cuentas grandes, mediante canal a cuentas medianas y por autoservicio o marketplace a las pequeñas.",
            "La cascada de márgenes explica cuánto se encarece un producto al pasar por niveles. Cada nivel fija su margen sobre su propio precio de venta, de modo que el precio de lista a público se descompone hacia atrás: si el minorista necesita 35 % sobre su venta, paga el 65 % del precio de lista; si el mayorista necesita 20 % sobre su venta, paga el 80 % de ese monto, y el fabricante recibe el resto. Conviene distinguir margen sobre precio de venta (utilidad dividida por precio) de recargo sobre costo (utilidad dividida por costo): un margen de 35 % equivale a un recargo de casi 54 %. Mezclar ambas medidas en una negociación es una fuente clásica de malentendidos, y quien no las distingue acaba firmando condiciones que no entendió.",
            "Los costos de transacción explican por qué se delega o se integra. Cuando vender exige activos específicos (formación técnica en el producto, inventario de repuestos, integración con sistemas del cliente), el socio que invierte queda expuesto: si el fabricante cambia de canal, la inversión se pierde. Esa exposición invita al oportunismo de ambos lados y se mitiga con contratos de plazo suficiente, exclusividad compensada, recompra de inventario y compensaciones de salida. Cuando la incertidumbre es alta o la transacción es muy frecuente y compleja, integrar verticalmente o vender directo suele costar menos que gobernar un contrato. Es la lógica que subyace a decisiones como abrir sucursales propias en las ciudades donde el negocio es grande y usar distribuidores donde es pequeño.",
            "La distribución con reventa es la forma habitual del mayoreo: el distribuidor compra, se hace dueño de la mercadería, asume el riesgo de inventario y de crédito, y revende en nombre propio. Los contratos de distribución suelen fijar territorio, metas mínimas de compra, estándares de servicio, uso de marca, plazos de pago y causales de término. Un punto sensible es el precio de reventa: sugerir precios es habitual; imponerlos puede tener consecuencias de libre competencia, y debe validarse con el programa de estudios jurídicos antes de redactar la cláusula. Otro punto sensible es el término: qué ocurre con el inventario, la clientela y las inversiones cuando la relación termina. Dejarlo sin definir convierte el último día del contrato en el día de mayor conflicto.",
            "La consignación invierte la lógica del riesgo. El consignante entrega mercadería y conserva su propiedad; el consignatario la exhibe y la vende por cuenta del dueño, y paga sólo cuando vende. Por eso el consignante financia el inventario y asume el riesgo de mercado, mientras el consignatario asume el de custodia. Aparecen dos riesgos que conviene separar. El riesgo de inventario es económico: el producto no rota, se daña o se vuelve obsoleto mientras inmoviliza capital. El riesgo de título es jurídico: si la propiedad sigue siendo del consignante, debe poder identificarse y recuperarse, y si el consignatario cae en insolvencia o sus acreedores intentan afectar sus bienes, la prueba de la titularidad depende de la documentación. Un inventario consignado sin guías, series y actas de recepción es un inventario difícil de reclamar.",
            "La franquicia combina marca, método y control. El franquiciador licencia su nombre y su sistema operativo; el franquiciado, un empresario independiente, invierte, opera y paga una cuota inicial y regalías. La promesa implícita es que el sistema funciona y puede replicarse; por eso la información precontractual veraz sobre costos, resultados reales y obligaciones es la parte más delicada del vínculo. Dos tensiones son estructurales: el franquiciador necesita uniformidad, y el franquiciado necesita rentabilidad local; y el franquiciador gana con ventas (regalías), mientras el franquiciado gana con utilidades. Una regalía alta sobre ventas puede empujar al franquiciador a expandirse hasta canibalizar a sus propios franquiciados. Los aspectos legales se derivan al programa jurídico; aquí interesa el diseño económico.",
            "El licenciamiento autoriza el uso de un intangible sin transferirlo. Un software con licencia de uso, una marca licenciada para producir y vender un producto, una patente licenciada a un fabricante, un contenido licenciado para su distribución: en todos los casos hay que definir alcance (qué usos), territorio, plazo, exclusividad, sublicencia, retribución (cuota fija, regalía por unidad o por ingreso, mínimos garantizados) y auditoría de las ventas informadas. La propiedad intelectual tiene un marco legal propio, como el de la {n:ley-17336}, que prevalece sobre lo que diga cualquier presentación comercial. Un buen licenciamiento separa lo que el licenciatario puede hacer con el activo de lo que sólo el titular puede decidir, y evita que una autorización de uso se interprete como cesión.",
            "Los canales de fabricantes organizan el mundo de los socios con reglas explícitas: niveles de socio según volumen o certificación, registro de oportunidades para evitar que dos socios disputen el mismo cliente, descuentos por rol (revendedor, integrador, proveedor de servicios), reembolsos por cumplimiento de metas y fondos de desarrollo de mercado. El diseño de esos programas condiciona la conducta del socio: si el descuento mayor está atado al volumen del trimestre, el socio acumulará pedidos al cierre; si está atado a certificaciones y retención, invertirá en capacidad. El indicador que más engaña es el sell-in, lo que el canal compra, porque puede subir mientras el sell-out, lo que el canal efectivamente vende al cliente final, se estanca, y el inventario del canal crece hasta que explota en devoluciones o liquidaciones.",
            "El conflicto de canal es una consecuencia previsible de tener más de una vía hacia el mismo cliente. Puede ser horizontal (dos distribuidores que compiten por la misma cuenta), vertical (el fabricante vende directo a un cliente que su distribuidor considera propio) o multicanal (el precio del sitio propio es menor que el del revendedor). Se contiene con reglas antes de que ocurra: segmentación por tipo de cliente, territorio o producto; registro de oportunidades con plazo; política de precios mínimos anunciados de forma compatible con las normas de competencia; compensación al canal cuando el fabricante cierra directo una cuenta que el socio desarrolló. Callar el conflicto no lo elimina: lo desplaza hacia el cliente, que percibe precios incoherentes, y hacia los socios, que dejan de invertir.",
        ],
        distinciones=[
            ("Distribuidor no es agente", "el distribuidor compra, es dueño de la mercadería y revende en nombre propio; el agente promueve o concluye negocios por cuenta de otro sin ser dueño del producto"),
            ("Consignación no es venta firme", "en la consignación la propiedad queda en el consignante y el inventario se financia con su capital; en la venta firme el comprador asume el riesgo desde la entrega"),
            ("Franquicia no es distribución", "el franquiciado opera el sistema completo del franquiciador con su marca y método; el distribuidor sólo revende el producto"),
            ("Licencia no es venta ni cesión", "licenciar autoriza ciertos usos de un intangible por un tiempo y bajo condiciones; ceder transfiere la titularidad"),
            ("Margen sobre precio no es recargo sobre costo", "35 % de margen equivale a un recargo de 53,8 %; confundirlos distorsiona la cascada"),
            ("Sell-in no es sell-out", "el primero mide la compra del canal y el segundo la venta al cliente final; sólo el segundo prueba demanda"),
            ("Precio sugerido no es precio impuesto", "recomendar un precio de reventa es una práctica común; exigirlo puede tener consecuencias de libre competencia que se derivan al programa jurídico"),
        ],
        metodo=[
            "dibujar los flujos (físico, titularidad, pago, información, promoción y riesgo) entre fabricante y cliente final",
            "asignar cada flujo al actor que lo ejecute con menor costo y registrar quién asume el riesgo asociado",
            "calcular la cascada de márgenes hacia atrás desde el precio de lista y el margen que necesita cada nivel",
            "comparar la contribución por unidad y por volumen entre venta directa y canal, incluido el costo de gestionar el canal",
            "elegir la figura contractual (reventa, consignación, franquicia o licencia) según propiedad, riesgo y control que se quiere conservar",
            "definir reglas de convivencia: segmentos, registro de oportunidades, precios anunciados y compensaciones",
            "fijar indicadores de salud del canal: sell-out, inventario en canal en semanas, tiempo de pago, quejas y rotación de socios",
            "revisar el diseño cada trimestre y documentar las condiciones de término antes de firmar",
        ],
        matriz_intro="La figura de canal correcta depende de quién debe cargar con el inventario, quién debe operar y cuánto control se quiere conservar. Esta matriz resume las decisiones más frecuentes.",
        matriz=[
            ("Producto simple, demanda estable, cliente disperso", "mayoreo con reventa firme", "existe distribuidor con capital y logística propios", "el fabricante pierde contacto con el cliente final y el precio se erosiona"),
            ("Producto nuevo, demanda no probada, punto de venta dispuesto a exhibir", "consignación acotada con inventario identificado", "hay guías, series, plazos de liquidación y reporte semanal", "el capital queda inmovilizado y la titularidad se vuelve difícil de probar"),
            ("Modelo de negocio replicable con marca fuerte y método documentado", "franquicia", "los resultados de unidades piloto sustentan la rentabilidad del franquiciado", "se vende una promesa de rentabilidad que no existe y se incurre en información engañosa"),
            ("Activo intangible que otros pueden explotar mejor", "licenciamiento con regalías y auditoría", "alcance, territorio, plazo y mínimos están definidos", "el licenciatario usa el activo fuera de lo autorizado o lo daña reputacionalmente"),
            ("Cuentas estratégicas con alta integración técnica", "venta directa con equipo propio", "el valor de la cuenta cubre el costo del equipo", "se cede la cuenta a un socio que no puede sostener el servicio"),
            ("Dos canales llegan al mismo cliente con precios distintos", "regla de segmentación y registro de oportunidades", "los socios conocen y firman la regla", "los socios dejan de invertir y el cliente percibe incoherencia"),
            ("El sell-in sube y el sell-out no", "frenar el despacho y revisar el inventario en canal", "se mide el inventario del canal en semanas de venta", "devoluciones y liquidaciones masivas dañan precio y relación"),
        ],
        ejemplo=dict(
            enunciado="Datos sintéticos de Ruta Andina SpA, todos netos de IVA. El lector de pagos RA-1 tiene precio de lista a público de CLP 100.000. El minorista necesita 35 % de margen sobre su precio de venta; el mayorista, 20 % sobre el suyo. El costo de fabricar y despachar cada unidad es CLP 38.000. En venta directa Ruta Andina asume CLP 22.000 por unidad en comercio electrónico, soporte y última milla y alcanza 300 locales por año. En canal alcanzaría 900 locales, pero cada unidad exige CLP 2.000 de gestión de socios (capacitación, incentivos y soporte de canal). Se pide la cascada, la contribución de cada modalidad y el volumen mínimo que justifica el canal.",
            pasos=[
                "Costo del minorista: 100.000 × (1 − 0,35) = 65.000. Su utilidad es 35.000 por unidad y su recargo sobre costo es 35.000 / 65.000 = 53,8 %.",
                "Costo del mayorista, que es el precio al que compra a Ruta Andina: 65.000 × (1 − 0,20) = 52.000. Su utilidad es 13.000 por unidad y su recargo es 13.000 / 52.000 = 25,0 %.",
                "Contribución de Ruta Andina en canal antes de gestión: 52.000 − 38.000 = 14.000 por unidad; después de la gestión de socios, 14.000 − 2.000 = 12.000.",
                "Contribución en venta directa: 100.000 − 38.000 − 22.000 = 40.000 por unidad. Con 300 locales, 300 × 40.000 = 12.000.000.",
                "Contribución del canal con 900 locales: 900 × 12.000 = 10.800.000, inferior a la directa, a pesar de triplicar el alcance.",
                "Volumen de equilibrio del canal: 12.000.000 / 12.000 = 1.000 unidades. Por debajo de ese volumen, vender directo deja más contribución.",
                "El margen del fabricante en el canal es 12.000 / 52.000 = 23,1 % sobre su precio de venta; en directo es 40.000 / 100.000 = 40 %. El canal sacrifica margen unitario a cambio de alcance.",
            ],
            resultado="El canal no se justifica con 900 locales: exige al menos 1.000 unidades para igualar la contribución directa. La decisión razonable es probar el canal en una región, medir sell-out y revisar si el costo de gestión de CLP 2.000 puede bajar, o si el canal alcanza más de 1.000 locales en 12 meses. Todos los datos son sintéticos y sólo ilustran el método.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina consigna 200 lectores RA-1 (costo CLP 38.000 cada uno) a una cadena de ferreterías, con precio de transferencia al consignatario de CLP 52.000. Al cabo de tres meses la cadena informa 120 unidades vendidas, devuelve 60 en buen estado y declara 20 dañadas por manipulación. El costo del capital de Ruta Andina es 2 % mensual. Se pide la utilidad de la consignación con y sin cláusula de custodia, y compararla con vender las 200 unidades en firme a un mayorista a CLP 52.000 con CLP 2.000 de gestión por unidad.",
            pasos=[
                "Ingreso por unidades vendidas: 120 × 52.000 = 6.240.000. Costo de esas unidades: 120 × 38.000 = 4.560.000. Contribución: 1.680.000.",
                "Capital inmovilizado: 200 × 38.000 = 7.600.000. Costo financiero de tres meses a 2 % mensual: 7.600.000 × 0,02 × 3 = 456.000 (cálculo simplificado, que supone el inventario completo durante todo el período).",
                "Utilidad antes de daños: 1.680.000 − 456.000 = 1.224.000.",
                "Daños: 20 × 38.000 = 760.000. Sin cláusula de custodia, los asume el consignante: 1.224.000 − 760.000 = 464.000.",
                "Con cláusula de custodia que obliga al consignatario a responder por daños al costo, la utilidad queda en 1.224.000 y el consignatario paga 760.000.",
                "Venta en firme de las 200 unidades: contribución 200 × (52.000 − 38.000 − 2.000) = 2.400.000, sin costo financiero relevante si el mayorista paga a treinta días, pero con riesgo de crédito.",
                "Ritmo observado: 120 de 200 unidades en tres meses (60 %). Al mismo ritmo el inventario completo tardaría 200 / 120 × 3 = 5 meses en rotar, lo que llevaría el costo financiero a 7.600.000 × 0,02 × 5 = 760.000 y reduciría aún más la utilidad.",
            ],
            resultado="La consignación deja entre 464.000 y 1.224.000 según la cláusula de custodia, frente a 2.400.000 de la venta en firme. Se justifica sólo como etapa de prueba de demanda para un producto nuevo, con inventario identificado por serie, plazos de liquidación, reporte semanal de ventas y responsabilidad por daños escritos. Datos sintéticos.",
        ),
        codigo=dict(
            titulo="Cascada de márgenes y volumen de equilibrio del canal",
            lenguaje="python",
            fuente='''def cascada(pvp, margen_minorista, margen_mayorista):
    """Precios hacia atrás desde el precio de lista; márgenes sobre precio de venta."""
    costo_minorista = pvp * (1 - margen_minorista)
    precio_fabricante = costo_minorista * (1 - margen_mayorista)
    return round(costo_minorista), round(precio_fabricante)

def contribucion(precio, costo, gestion=0):
    return precio - costo - gestion

def volumen_equilibrio(contrib_directa_total, contrib_unitaria_canal):
    """Unidades que debe vender el canal para igualar la contribución directa."""
    return contrib_directa_total / contrib_unitaria_canal

if __name__ == "__main__":
    pvp, costo = 100_000, 38_000
    c_min, p_fab = cascada(pvp, 0.35, 0.20)
    directa = contribucion(pvp, costo, 22_000) * 300
    unit_canal = contribucion(p_fab, costo, 2_000)
    print("costo minorista:", c_min)
    print("precio fabricante:", p_fab)
    print("contribución directa:", directa)
    print("contribución canal 900:", unit_canal * 900)
    print("volumen de equilibrio:", volumen_equilibrio(directa, unit_canal))
    assert (c_min, p_fab) == (65_000, 52_000)
    assert directa == 12_000_000 and unit_canal * 900 == 10_800_000
    assert volumen_equilibrio(directa, unit_canal) == 1_000''',
            explicacion="El código reproduce el ejemplo resuelto: calcula la cascada hacia atrás, compara la contribución directa con la del canal y obtiene el volumen de equilibrio. Cambia los márgenes o el costo de gestión y observa cómo se mueve el punto en que el canal deja de convenir. Las aserciones fallan si el cálculo se aparta de las cifras del ejemplo, lo que permite usarlo como prueba.",
        ),
        glosario=[
            ("canal de distribución", "distribution channel", "conjunto de actores que llevan un producto del fabricante al usuario final"),
            ("mayorista", "wholesaler", "intermediario que compra en volumen, mantiene inventario y revende a minoristas"),
            ("consignación", "consignment", "entrega de mercadería para su venta por cuenta del dueño, sin transferir la propiedad"),
            ("franquicia", "franchise", "licencia de marca y método para operar un negocio con inversión del franquiciado"),
            ("licenciamiento", "licensing", "autorización de uso de un activo intangible bajo condiciones y retribución"),
            ("sell-in", "sell-in", "ventas del fabricante al canal"),
            ("sell-out", "sell-out", "ventas del canal al cliente final"),
            ("conflicto de canal", "channel conflict", "disputa entre actores del mismo proveedor por clientes, precios o territorios"),
            ("regalía", "royalty", "pago periódico por el uso de un activo o sistema, habitualmente sobre ventas"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "redacción y revisión de contratos de distribución, consignación, franquicia y licencia, libre competencia y propiedad intelectual"),
            ("modern-business-creation-program", "modelo de negocio, estructura de costos y diseño de la propuesta de valor del canal"),
            ("commerce-operating-system", "operación logística, inventario y conciliación de ventas del canal"),
        ],
        casos=[
            ("básico", "Un fabricante vende a un mayorista con 20 % de margen y a un minorista con 35 %. Un gerente sostiene que el precio final se debe bajar un 10 % «recortando intermediarios» sin cambiar nada más.", "Se recalcula la cascada: eliminar un nivel no elimina sus funciones. Alguien debe almacenar, fraccionar, financiar y soportar. Antes de decidir se pregunta quién asumirá cada función y a qué costo; sólo si lo hace con menor costo que el mayorista conviene recortarlo."),
            ("intermedio", "Un distribuidor regional informa compras récord al fabricante (sell-in sube 40 %), pero las ventas al cliente final apenas crecen 5 %. El distribuidor pide más descuento por volumen.", "Se mide el inventario en canal en semanas de venta antes de conceder nada. Si supera lo razonable, se detiene el despacho extra, se acuerda un plan de rotación y se cambia el descuento de volumen por uno ligado a sell-out y retención. De lo contrario se financia con descuentos una acumulación que terminará en liquidación."),
            ("avanzado", "Un fabricante lanza su sitio con precios 8 % menores que los de su principal revendedor. El revendedor amenaza con retirar la marca y exige exclusividad de territorio.", "Se separa el reclamo legítimo (conflicto vertical sin reglas) de la exigencia riesgosa (exclusividad). Se propone segmentación por tipo de cliente, precio publicado coherente, registro de oportunidades y compensación por cuentas desarrolladas por el revendedor. La política de precios y la exclusividad se validan con el programa jurídico antes de firmar."),
            ("experto", "Una cadena ofrece vender un producto nuevo del fabricante sólo en consignación, sin contrato escrito, «por confianza». El fabricante tiene el inventario disponible y la urgencia de entrar al punto de venta.", "Se acepta la consignación sólo con documentación mínima: guía de despacho, listado por serie, acta de recepción, plazo de liquidación, reporte semanal, responsabilidad por daños y por pérdida, derecho de inspección y de retiro. La urgencia no justifica asumir sin prueba el riesgo de título."),
        ],
        riesgos=[
            ("Jurídico", "Imponer precios de reventa, repartir territorios entre competidores o excluir socios sin criterio puede afectar la libre competencia; una consignación sin documentación debilita la prueba de titularidad; una franquicia con información precontractual incompleta puede generar responsabilidad. Estos puntos se derivan a integral-legal-studies-program y se contrastan con la norma vigente."),
            ("Ético", "Presentar resultados de franquicias piloto como si fueran el promedio esperado, o cargar al socio inventario que no podrá rotar para cumplir una cuota de sell-in, es aprovecharse de la asimetría de información."),
            ("Comercial", "Un canal sobredimensionado inmoviliza capital y diluye el margen; un canal débil deja clientes sin servicio y entrega la relación a un competidor. En ambos casos el costo aparece meses después."),
            ("Reputacional", "Los conflictos entre socios y fabricante se conocen en el sector; la reputación de «mal socio» se traduce en dificultad para reclutar distribuidores y en precios más altos de entrada."),
            ("Financiero", "La consignación y el crédito al canal consumen capital de trabajo; sin medición de rotación y de mora, la utilidad contable puede ocultar un deterioro de caja."),
        ],
        ejercicios=[
            "Calcula la cascada de un producto con precio de lista CLP 250.000, margen de minorista de 40 % y de mayorista de 15 %. Obtén el precio al fabricante y el recargo sobre costo de cada nivel.",
            "Dibuja los seis flujos de un canal que conozcas y escribe quién ejecuta cada uno y quién carga con su riesgo. Señala un flujo sin responsable claro.",
            "Para el ejemplo de Ruta Andina, calcula el volumen de equilibrio del canal si el costo de gestión baja a CLP 1.000 por unidad y a CLP 3.000. Explica el efecto.",
            "Redacta cinco cláusulas mínimas de una consignación (identificación, plazos, informes, custodia, retiro) y explica el riesgo que cubre cada una.",
            "Compara franquicia y distribución para un negocio de servicios con marca regional. Indica propiedad, riesgo, control y quién opera en cada caso.",
            "Diseña una regla de convivencia para el conflicto entre el sitio propio de un fabricante y su principal revendedor, con segmentos, precios y compensación.",
            "Elige un producto cuyo canal cambiaste o podrías cambiar y estima el sell-out mensual y las semanas de inventario en canal. Concluye si el canal está sano.",
        ],
        errores=[
            ("Confundir margen sobre precio con recargo sobre costo", "Declara siempre la base: un margen de 35 % sobre precio es un recargo de 53,8 % sobre costo."),
            ("Medir el canal por sell-in", "Mide sell-out e inventario en canal; el sell-in puede subir mientras la demanda real se estanca."),
            ("Eliminar intermediarios sin reasignar sus funciones", "Antes de recortar un nivel, asigna quién almacena, fracciona, financia y da soporte, y a qué costo."),
            ("Consignar sin documentación", "Identifica por serie, firma actas y fija plazos de liquidación y responsabilidad por daño o pérdida."),
            ("Prometer exclusividad sin metas ni compensación de salida", "Condiciona la exclusividad a metas y define recompra de inventario y compensaciones al término."),
            ("Vender la franquicia con cifras optimistas", "Informa resultados reales y distribución de resultados de las unidades piloto, incluidas las que no funcionaron."),
        ],
        rubrica=[
            ("Cascada y cálculo", "30 %", "obtiene precios, márgenes y recargos con la base correcta y verifica el resultado"),
            ("Elección de figura de canal", "25 %", "distingue reventa, consignación, franquicia y licencia por propiedad, riesgo y control"),
            ("Análisis de conflicto y reglas", "25 %", "identifica el tipo de conflicto y propone reglas verificables"),
            ("Indicadores y supuestos", "20 %", "usa sell-out e inventario en canal y declara que los datos son sintéticos"),
        ],
        preguntas=[
            "¿Qué seis flujos recorren un canal y por qué conviene asignarlos al actor que los ejecuta con menor costo?",
            "¿Por qué eliminar un intermediario no elimina sus funciones? Da un ejemplo numérico.",
            "¿En qué se diferencian el riesgo de inventario y el riesgo de título en una consignación?",
            "¿Qué diferencia a un distribuidor, un franquiciado y un licenciatario en propiedad, operación y retribución?",
            "¿Por qué el sell-in puede engañar y qué indicador lo complementa?",
            "¿Qué reglas contienen el conflicto entre venta directa y distribuidores sin ocultarlo al cliente?",
            "¿Cuándo se justifica integrar en lugar de delegar, según la lógica de los costos de transacción?",
        ],
        normas=["ley-19496", "ley-17336"],
        refs=[("coughlan-channels", "flujos-de-canal"), ("williamson", "costos-de-transaccion"), ("kotler", "canales"), ("flint", "valor-canal"), ("nagle", "cascada")],
    ),
    dict(
        n="05", slug="marketplaces-referidos-afiliacion-y-servicios-tecnologicos",
        titulo="Marketplaces, referidos, afiliación e intermediación de servicios tecnológicos y profesionales",
        nivel="2 · Aplicación", anfitriona="15.11", lab="09",
        pregunta="¿Qué aporta realmente una plataforma o un referidor a una venta, cuánto cobra por ello y qué debe saber el cliente sobre esa relación comercial para decidir con libertad?",
        tesis="Los marketplaces, los programas de referidos y de afiliación y la intermediación de servicios tecnológicos y profesionales comparten una estructura: un tercero pone en contacto a quien ofrece con quien necesita, y cobra por ello. Lo que cambia es el grado de intervención: la plataforma fija reglas y cobra una tasa por transacción; el referidor sólo recomienda; el afiliado recomienda con un enlace que registra la venta; el integrador o revendedor de tecnología agrega implementación y soporte; el intermediario profesional conecta con quien prestará un servicio por el que responde. La clase enseña a calcular la economía de cada modelo, a medir su aporte real (qué habría ocurrido sin el intermediario) y a diseñar la divulgación de la relación comercial, que es la condición ética y legal para que la recomendación sea creíble.",
        resultados=["calcular el take rate de una plataforma y el margen real de un vendedor tras todas las tarifas", "explicar la economía de dos lados y los riesgos de dependencia de un marketplace", "diseñar un programa de referidos o afiliación con atribución, ventana, comisión, reversión y controles de fraude", "distinguir reventa, integración, agencia y referencia en servicios tecnológicos y atribuir responsabilidad de soporte", "redactar una divulgación clara de la relación comercial y definir qué se informa al cliente"],
        def_simple="Un intermediario de plataforma o de referencia cobra por acercar a quien vende con quien compra; su recomendación sólo merece confianza si el cliente sabe que el intermediario gana algo.",
        def_formal="Intermediación mediante plataforma o referencia es la actividad por la cual un tercero facilita el encuentro y, según el caso, la transacción entre oferentes y demandantes, sin ser parte de la prestación principal o siéndolo en grado variable, a cambio de una tarifa, comisión o pago por resultado. Su evaluación exige medir el aporte incremental del intermediario, asignar responsabilidades entre las partes y garantizar que la relación comercial sea conocida por quien recibe la recomendación.",
        conceptos=[
            ("marketplace", "plataforma que reúne vendedores independientes y compradores, fija reglas y cobra por el acceso o por transacción"),
            ("take rate", "proporción del valor transado (GMV) que la plataforma retiene como ingreso: comisiones, pagos y publicidad sobre el total vendido"),
            ("GMV", "valor bruto de mercadería transada en la plataforma, que no equivale a los ingresos de la plataforma"),
            ("efecto de red", "beneficio que cada participante recibe por la presencia de otros, en el mismo lado o en el lado opuesto"),
            ("referido", "recomendación de un cliente potencial a un proveedor, sin negociar ni concluir el negocio, pagada habitualmente por resultado"),
            ("afiliación", "programa en que un tercero promociona con un enlace rastreable y recibe comisión por ventas atribuidas"),
            ("atribución", "regla que asigna una venta a un canal o afiliado, por último clic, primer clic o aporte ponderado"),
            ("incrementalidad", "parte de las ventas atribuidas que no habría ocurrido sin la acción del intermediario"),
            ("divulgación", "información clara y visible sobre la existencia de una relación comercial entre quien recomienda y quien se beneficia"),
        ],
        fundamentos=[
            "Un marketplace vende tres cosas al vendedor: descubrimiento (tráfico que no tendría por sí solo), confianza (reputación de la plataforma, reseñas, garantías) y fricción baja (pagos, catálogo, a veces logística). A cambio cobra una tarifa y exige reglas: precios, plazos de entrega, política de devoluciones, uso de datos. El vendedor gana alcance y pierde tres activos: la relación directa con el cliente, el control de precio y la visibilidad de datos. Esa cesión no es un defecto, es el precio del servicio, pero debe estar en el cálculo. Un vendedor que depende del marketplace para más de la mitad de sus ventas no tiene un canal, tiene un único cliente, con todo lo que eso significa en poder de negociación.",
            "La economía de dos lados explica por qué las plataformas se comportan como lo hacen. Necesitan compradores para atraer vendedores y vendedores para atraer compradores, y suelen subsidiar al lado más sensible al precio o más escaso para arrancar. Una vez consolidadas, cobran donde la disposición a pagar es mayor. Los efectos de red hacen que ganen los grandes, pero la multiplataforma (el vendedor que opera en varias) y la entrada de nichos limitan ese poder. Para quien intermedia, hay dos preguntas distintas: si la plataforma resuelve un problema real de encuentro, y si el vendedor puede quedar atrapado cuando suba la tarifa. El análisis de las cinco fuerzas se aplica de manera directa: el poder de negociación de la plataforma sobre el vendedor crece con su cuota de tráfico.",
            "El take rate se calcula como ingresos de la plataforma divididos por el GMV, y su descomposición importa: comisión por venta, cargos por medios de pago, publicidad pagada dentro de la plataforma (el vendedor paga por aparecer mejor), servicios logísticos y suscripción. La suma de todos puede ser mucho mayor que la comisión que figura en la portada. El vendedor debe calcular su margen unitario neto incorporando cada elemento, más el costo esperado de devoluciones y el envío subsidiado, y comparar contra el margen del canal propio incluido el costo de adquirir al cliente. Sin ese cálculo, la plataforma parece barata por tráfico y resulta cara por tarifas acumuladas.",
            "Los referidos son la forma más simple de intermediación: alguien recomienda a otro y recibe un pago si hay resultado. El referidor no negocia, no concluye el contrato y no responde por la prestación; por eso conviene distinguir su rol de un agente o comisionista, que sí actúa por cuenta de otro. La simplicidad no libera de obligaciones. Si el referido recibe una recomendación presentada como independiente, debe saber que hay un pago detrás. Si el proveedor paga más a quien envía más clientes, aparece un incentivo a recomendar sin criterio. Un programa de referidos serio define quién puede referir, qué se considera un referido válido, cuánto se paga, cuándo se paga y qué ocurre si el cliente no compra o se retracta.",
            "La afiliación industrializa el referido mediante enlaces y cookies. Cada clic registra una marca en el navegador; si dentro de una ventana (por ejemplo, treinta días) el usuario compra, la plataforma atribuye la venta al afiliado. La regla de atribución condiciona todo. Con último clic gana quien aparece justo antes de la compra, aunque el cliente ya estuviera decidido; con primer clic gana quien lo descubrió, aunque no haya cerrado; los modelos ponderados reparten, y los experimentos controlados miden la incrementalidad. Quien paga comisiones por ventas que habrían ocurrido igual está comprando una ilusión, y la pregunta correcta para auditar un programa no es cuántas ventas atribuye, sino cuántas ventas adicionales produce.",
            "El fraude de afiliados es previsible y se controla con diseño. Las formas habituales son el relleno de cookies (cookie stuffing), que coloca marcas sin que el usuario haya hecho clic; las extensiones de cupones que inyectan el enlace de afiliado en la página de pago aunque el usuario ya iba a comprar; los sitios que imitan la marca para capturar búsquedas; los registros falsos o autoreferidos para cobrar comisiones, y las ventas que luego se devuelven. Los controles son: ventana corta, exclusión de clientes existentes, revisión de cupones, retención de pagos por un período de devolución, reversión de comisiones por cancelación, límites por afiliado y muestreo de calidad. Un programa sin reversión paga por ventas que nunca existieron.",
            "La divulgación de la relación comercial es el eje ético de todo el capítulo. Una recomendación vale porque se supone independiente; si el recomendador cobra, el receptor tiene derecho a saberlo para ponderar el consejo. Ocultar el pago convierte una opinión en publicidad encubierta, y la normativa de consumo contempla sanciones por publicidad engañosa. La divulgación debe estar cerca del enlace, ser inequívoca, usar lenguaje simple y mantenerse visible en el formato (video, publicación, correo). Las obras sobre influencia recuerdan que la autoridad percibida es una palanca poderosa de decisión, por lo que quien la usa tiene una responsabilidad mayor: la credibilidad no se presta, y gastarla en recomendaciones pagadas sin aviso destruye el activo que se vendía.",
            "En servicios tecnológicos hay cuatro figuras que conviene separar. El revendedor compra licencias o servicios y los revende, con margen y a veces con obligaciones de soporte de primer nivel. El integrador agrega ingeniería: implementa, configura, conecta y mantiene, y su valor está en la mano de obra y el conocimiento del cliente. El agente o referidor de tecnología conecta con un proveedor y cobra una comisión por contrato firmado. El marketplace de software (de nube o de aplicaciones) entrega descubrimiento, facturación consolidada y compra simplificada por una tarifa sobre las ventas. La responsabilidad cambia: quién firma con el cliente, quién responde ante una caída, quién entrega la licencia, quién cobra y quién custodia datos. Esa asignación debe quedar escrita antes de la venta, no después del incidente.",
            "La intermediación de servicios profesionales agrega una capa de responsabilidad. Quien conecta a un cliente con un consultor, un abogado, un contador o un especialista técnico no ejecuta la prestación, pero su elección de a quién recomendar afecta al cliente. Los puntos de control son: verificar credenciales y antecedentes del profesional, declarar si hay pago por derivación, no prometer resultados que dependen del profesional, no ejercer funciones reservadas, definir cómo se manejan honorarios (por hora, por proyecto, por resultado) y cómo se resuelven los reclamos. Algunas profesiones reguladas imponen reglas propias sobre publicidad, derivación y reparto de honorarios; esas reglas mandan sobre el modelo comercial y deben contrastarse con el programa de estudios jurídicos antes de lanzar el servicio.",
            "Los datos personales atraviesan todos estos modelos. Un referido implica transmitir datos de una persona a un tercero; un marketplace procesa datos de compradores y vendedores; un integrador accede a datos del cliente para implementar. Hay que decidir quién es responsable del tratamiento y quién encargado, con qué finalidad se usan los datos, si hay consentimiento u otra base de licitud y qué ocurre al término del contrato. La {n:ley-21719} actualiza el marco chileno y reemplaza de manera progresiva a la {n:ley-19628}; se enseña como restricción de diseño. Compartir listas de leads con terceros sin base clara es el error más frecuente de los programas de referidos y el más caro cuando aparece un reclamo.",
        ],
        distinciones=[
            ("Referir no es representar", "el referidor recomienda y puede cobrar, pero no negocia ni compromete a la empresa; el representante actúa con facultades por cuenta de otro"),
            ("GMV no es ingreso", "el valor transado no es lo que la plataforma gana; lo que gana es el take rate sobre ese valor"),
            ("Atribución no es incrementalidad", "atribuir una venta a un enlace no prueba que el enlace la causó; la incrementalidad exige comparar con lo que habría ocurrido sin él"),
            ("Marketplace no es canal propio", "el vendedor usa un canal ajeno con reglas ajenas; el cliente es de la plataforma antes de ser del vendedor"),
            ("Revender no es integrar", "el revendedor traslada un producto con margen; el integrador vende conocimiento y mano de obra para que el producto funcione"),
            ("Recomendar no es asesorar", "una recomendación comercial no reemplaza la asesoría profesional; mezclarlas confunde al cliente y expone al intermediario"),
            ("Divulgar no es esconder una nota al pie", "la divulgación debe ser visible y comprensible en el momento de la recomendación, no estar escondida en un documento aparte"),
        ],
        metodo=[
            "describir qué hace la plataforma o el intermediario por cada lado y qué problema de encuentro resuelve",
            "calcular el take rate real y el margen unitario neto del vendedor incluyendo cada tarifa, envío y devoluciones",
            "definir la regla de atribución, la ventana y los criterios de elegibilidad antes de pagar la primera comisión",
            "medir la incrementalidad con un grupo de control o con una comparación antes y después",
            "diseñar controles de fraude: exclusión de clientes existentes, retención de pago, reversión por cancelación y muestreo",
            "asignar por escrito responsabilidades de contratación, soporte, cobro y datos entre las partes",
            "redactar la divulgación de la relación comercial con ubicación, lenguaje y formato verificables",
            "revisar trimestralmente concentración de ventas, calidad de los referidos y reclamos asociados",
        ],
        matriz_intro="El modelo adecuado depende del grado de intervención del intermediario y de la responsabilidad que asume. Esta matriz ordena las decisiones más frecuentes.",
        matriz=[
            ("Se quiere probar demanda con poca inversión", "vender en un marketplace con tope de inversión publicitaria", "el margen neto cubre la adquisición y se mide la dependencia", "el vendedor termina cautivo y con margen decreciente"),
            ("Se quiere recompensar recomendaciones de clientes actuales", "programa de referidos con pago por cliente nuevo y divulgación", "se definen elegibilidad, plazo y reversión", "se pagan comisiones por clientes que habrían llegado igual"),
            ("Se quiere escalar tráfico con terceros", "afiliación con ventana corta, exclusiones y retención", "existe medición de incrementalidad y auditoría de afiliados", "se paga por cookies inyectadas y por ventas que se devuelven"),
            ("La venta de tecnología exige implementación", "integrador con contrato de servicio y SLA", "responsabilidad de soporte y de datos está escrita", "nadie responde cuando el sistema cae"),
            ("La plataforma conecta con profesionales regulados", "modelo de conexión con verificación y divulgación", "el contrato excluye ejercer la profesión y declara el pago por derivación", "se promete un resultado profesional o se reparten honorarios de modo prohibido"),
            ("Un afiliado influyente no divulga el pago", "exigir divulgación o suspender el enlace", "el contrato de afiliación lo establece y se audita", "publicidad engañosa y pérdida de credibilidad de la marca"),
            ("Un lead se comparte con otra empresa", "compartir sólo con base de licitud y finalidad clara", "existe consentimiento o contrato de tratamiento", "reclamo por datos personales y sanciones"),
        ],
        ejemplo=dict(
            enunciado="Datos sintéticos de Ruta Andina SpA, netos de IVA. Ruta Andina vende el lector RA-1 en un marketplace a CLP 100.000. La plataforma cobra 12 % de comisión de venta, 3,5 % por medio de pago y 5 % de publicidad interna para posicionar el producto. El envío subsidiado cuesta CLP 2.500 por unidad. Se estima que 4 % de las unidades se devuelve y cada devolución cuesta CLP 6.000 en logística y pérdida de valor. El costo de producto y despacho es CLP 38.000. Se pide el take rate de la plataforma, el margen neto del vendedor y el efecto de subir la publicidad en tres puntos.",
            pasos=[
                "Ingresos de la plataforma por unidad: 12.000 (comisión) + 3.500 (pago) + 5.000 (publicidad) = 20.500. Take rate = 20.500 / 100.000 = 20,5 %, no el 12 % que figura como comisión.",
                "Costo esperado de devolución por unidad: 0,04 × 6.000 = 240.",
                "Margen neto del vendedor = 100.000 − 20.500 − 38.000 − 2.500 − 240 = 38.760, equivalente a 38,76 % del precio.",
                "Si la publicidad sube de 5 % a 8 %, el cargo adicional es 3.000 por unidad y el margen neto baja a 35.760, o 35,76 %.",
                "Visión de la plataforma: con 1.000 unidades vendidas, el GMV es 100.000.000 y los ingresos son 20.500.000; la plataforma capta cerca de un tercio del margen bruto del vendedor (20.500 de 100.000 − 38.000 = 62.000, o sea 33,1 %).",
                "Comparación con el canal propio: si el margen de venta directa es 40 % antes de adquirir al cliente, el marketplace entrega 38,76 % ya incluyendo adquisición, que en directo habría costado publicidad propia.",
                "Conclusión de concentración: si más de la mitad de las ventas de Ruta Andina depende de este marketplace, un aumento de tarifas de cinco puntos reduciría el margen a 33,76 % sin que la empresa pueda trasladarlo con facilidad.",
            ],
            resultado="El marketplace es rentable pero su costo real (20,5 %) casi duplica la comisión visible, y la dependencia es el riesgo principal. La decisión es usarlo para ganar alcance, topar la inversión publicitaria, medir el costo de adquisición frente al directo y construir una base propia de clientes. Datos sintéticos.",
        ),
        ejemplo2=dict(
            enunciado="Ruta Andina ofrece su plan anual (CLP 59.000 al mes, CLP 708.000 al año) por afiliación: 15 % del primer año, con ventana de 30 días. Un afiliado envía 1.000 clics y el sistema le atribuye 10 ventas por último clic. La auditoría revela que 3 ventas llegaron por un cupón filtrado cuyo enlace se activó en el pago, y que 2 eran clientes que ya tenían cuenta. De las 5 restantes, 1 cancela dentro de los 60 días y se reembolsa. El margen bruto del plan es 75 % y la cancelación mensual de clientes es 3 %. Se pide la comisión sin auditoría y con auditoría, y la relación entre el valor de vida del cliente y el costo de adquisición.",
            pasos=[
                "Comisión por venta: 0,15 × 708.000 = 106.200.",
                "Pago sin auditoría: 10 × 106.200 = 1.062.000. Tasa de conversión del clic a venta atribuida: 10 / 1.000 = 1 %.",
                "Ventas elegibles: 10 − 3 (cupón inyectado) − 2 (clientes existentes) = 5. Tras la cancelación, 5 − 1 = 4 ventas netas.",
                "Pago con auditoría: 4 × 106.200 = 424.800. Pago evitado: 1.062.000 − 424.800 = 637.200, o 60 % del pago inicial.",
                "Valor de vida del cliente: margen mensual 0,75 × 59.000 = 44.250; vida esperada 1 / 0,03 ≈ 33,3 meses; valor de vida = 44.250 / 0,03 = 1.475.000.",
                "Relación valor de vida / costo de adquisición con la comisión legítima: 1.475.000 / 106.200 ≈ 13,9. Si se hubiera pagado sin auditar, el costo por cliente genuinamente nuevo sería 1.062.000 / 4 = 265.500 y la relación caería a 1.475.000 / 265.500 ≈ 5,6.",
                "Lectura: el programa es rentable aun pagando 15 %, pero sin controles pagaba 2,5 veces más por cada cliente realmente adicional.",
            ],
            resultado="La auditoría de atribución evita pagar 637.200 en este afiliado y muestra que la rentabilidad del programa depende de las reglas de elegibilidad y reversión, no de la comisión. Antes de ampliar el programa se incorporan exclusión de clientes existentes, retención de pago de 60 días y revisión de cupones. Datos sintéticos.",
        ),
        codigo=dict(
            titulo="Auditoría de comisiones de afiliación y relación valor de vida / adquisición",
            lenguaje="python",
            fuente='''def comision_unitaria(precio_anual, tasa):
    return precio_anual * tasa

def auditar(ventas_atribuidas, inyectadas, existentes, canceladas):
    """Devuelve las ventas netas elegibles de un afiliado."""
    elegibles = ventas_atribuidas - inyectadas - existentes
    return max(elegibles - canceladas, 0)

def valor_de_vida(precio_mensual, margen, cancelacion_mensual):
    return precio_mensual * margen / cancelacion_mensual

if __name__ == "__main__":
    com = comision_unitaria(59_000 * 12, 0.15)
    sin_auditoria = 10 * com
    netas = auditar(10, 3, 2, 1)
    con_auditoria = netas * com
    vida = valor_de_vida(59_000, 0.75, 0.03)
    print("comisión unitaria:", round(com))
    print("pago sin auditoría:", round(sin_auditoria))
    print("pago con auditoría:", round(con_auditoria), "ventas netas:", netas)
    print("pago evitado:", round(sin_auditoria - con_auditoria))
    print("valor de vida:", round(vida))
    print("relación vida/adquisición legítima:", round(vida / com, 1))
    print("relación sin auditar:", round(vida / (sin_auditoria / netas), 1))
    assert round(com) == 106_200 and netas == 4
    assert round(sin_auditoria - con_auditoria) == 637_200
    assert round(vida) == 1_475_000''',
            explicacion="El código convierte las reglas de elegibilidad en una función de auditoría y compara el costo por cliente genuino con y sin controles. Modifica los parámetros de ventas inyectadas, existentes y canceladas para observar cuánto se paga de más cuando no se auditan. Las aserciones verifican las cifras del segundo ejemplo.",
        ),
        glosario=[
            ("marketplace", "marketplace", "plataforma que reúne vendedores y compradores y cobra por el acceso o por transacción"),
            ("tasa de captura", "take rate", "proporción del valor transado que la plataforma retiene como ingreso"),
            ("valor bruto de mercadería", "gross merchandise value (GMV)", "total de ventas transadas en la plataforma antes de tarifas y devoluciones"),
            ("efecto de red", "network effect", "beneficio que cada participante obtiene por la presencia de otros"),
            ("afiliado", "affiliate", "tercero que promociona con un enlace rastreable y cobra por ventas atribuidas"),
            ("atribución", "attribution", "regla que asigna una venta a un canal o a un afiliado"),
            ("relleno de cookies", "cookie stuffing", "colocación de marcas de afiliado sin acción del usuario para cobrar comisiones indebidas"),
            ("revendedor de valor agregado", "value-added reseller (VAR)", "revendedor que agrega implementación o servicios al producto que vende"),
            ("divulgación de relación comercial", "affiliate disclosure", "aviso claro de que quien recomienda recibe un beneficio"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "publicidad y consumo, protección de datos, responsabilidad de plataformas y regulación de profesiones reglamentadas"),
            ("commerce-operating-system", "operación del catálogo, pedidos, devoluciones y conciliación de pagos en marketplaces"),
            ("modern-business-creation-program", "modelos de plataforma, efectos de red y estrategia de entrada de dos lados"),
        ],
        casos=[
            ("básico", "Un cliente satisfecho ofrece recomendar a Ruta Andina con sus colegas de peluquerías a cambio de un mes gratis por cada referido que contrate. No sabe si debe decirlo.", "Se acepta el programa con una regla simple: el cliente debe avisar a cada persona que recibirá un beneficio si contrata. El referido valida el aviso y la empresa no comparte datos de quien no consintió. El beneficio es proporcional y se revierte si el referido cancela en el plazo definido."),
            ("intermedio", "Un afiliado con gran audiencia reseña el plan de Ruta Andina como «el mejor del mercado» sin mencionar la comisión. Genera 40 ventas en una semana, aunque la tasa de cancelación a 60 días de ese grupo es 35 %.", "Se pide corregir la publicación con divulgación visible, se retiene el pago hasta cumplir la ventana de cancelación y se revisa si las afirmaciones comparativas pueden sustentarse. Se mide la calidad de esos clientes antes de aumentar la comisión."),
            ("avanzado", "Un integrador tecnológico vende una solución de Ruta Andina a un municipio con una promesa de disponibilidad de 99,9 % que no está en el contrato del fabricante. Al primer corte, el municipio reclama a Ruta Andina.", "Se revisa qué firmó cada parte y qué prometió quién. Si la promesa sólo la hizo el integrador, la responsabilidad primaria es suya, pero Ruta Andina corrige su programa: manual de lo que puede prometerse, auditoría de propuestas y cláusula expresa de que el integrador no ofrece garantías en nombre del fabricante."),
            ("experto", "Una plataforma de conexión con consultores cobra 20 % de los honorarios y recibe un pago adicional de una firma de formación por recomendar sus cursos a los clientes que requieren «habilitación». No lo informa.", "El pago de la firma de formación es un conflicto de interés y debe divulgarse o eliminarse. Se separan la conexión (sujeta a la tarifa) y la recomendación de cursos (sujeta a divulgación), se verifica que ninguna recomendación sea condición para contratar y se canaliza cualquier reclamo."),
        ],
        riesgos=[
            ("Jurídico", "La publicidad sin divulgación de la relación comercial puede ser engañosa según {n:ley-19496}; el intercambio de datos de referidos exige base de licitud conforme a {n:ley-19628} y {n:ley-21719}; las profesiones reglamentadas tienen normas propias de publicidad y derivación que se contrastan con el programa jurídico."),
            ("Ético", "Recomendar a quien paga más en lugar de a quien mejor sirve, o ocultar el pago por derivación, traiciona al cliente que confía en la recomendación."),
            ("Comercial", "La dependencia de un marketplace y las comisiones pagadas por ventas no incrementales erosionan el margen sin que el equipo lo perciba hasta que sube la tarifa."),
            ("Reputacional", "Un fraude de afiliados descubierto o una recomendación pagada sin aviso dañan la credibilidad de la marca y de todos los recomendadores asociados."),
            ("Financiero", "La reversión de comisiones y las devoluciones desfasadas generan cuentas por cobrar al afiliado y un pasivo contingente para quien paga demasiado pronto."),
        ],
        ejercicios=[
            "Calcula el take rate y el margen neto del vendedor si la comisión es 15 %, el pago 3 %, la publicidad 6 %, el envío CLP 3.000, la devolución esperada CLP 300 y el costo del producto CLP 45.000 sobre un precio de CLP 120.000.",
            "Redacta el reglamento de un programa de referidos de tres párrafos: quién puede referir, qué se considera referido válido, cuánto y cuándo se paga, cuándo se revierte y qué se divulga.",
            "Diseña un experimento para medir la incrementalidad de un afiliado de cupones: grupo de control, métrica, duración y criterio de decisión.",
            "Escribe dos divulgaciones de relación comercial, una para un video y otra para un correo electrónico, que cumplan con visibilidad y lenguaje simple.",
            "Clasifica cinco situaciones como reventa, integración, agencia o referencia y asigna responsabilidad de soporte, de contratación y de datos.",
            "Redacta una cláusula de contrato de afiliación que prohíba el relleno de cookies y las extensiones de cupones sin autorización y que establezca la consecuencia.",
            "Analiza la concentración de ventas de una empresa que vende 60 % por un solo marketplace y propone tres acciones de mitigación con indicador.",
        ],
        errores=[
            ("Mirar sólo la comisión visible del marketplace", "Calcula el take rate completo con pago, publicidad, logística y devoluciones."),
            ("Pagar por ventas atribuidas sin medir incrementalidad", "Excluye clientes existentes y mide qué habría ocurrido sin el afiliado."),
            ("Pagar la comisión el día de la venta", "Retén el pago hasta cumplir la ventana de cancelación y devolución."),
            ("Esconder la divulgación en un documento aparte", "Colócala junto a la recomendación, visible y en lenguaje simple."),
            ("Compartir bases de referidos sin base de licitud", "Define finalidad, consentimiento o contrato de tratamiento antes de transmitir datos."),
            ("Prometer en nombre del fabricante lo que el contrato no ofrece", "Entrega un manual de lo que los socios pueden y no pueden prometer y audítalo."),
        ],
        rubrica=[
            ("Economía de plataforma", "25 %", "calcula take rate y margen neto con todas las tarifas y compara con el canal propio"),
            ("Diseño de referidos y afiliación", "30 %", "define atribución, ventana, elegibilidad, reversión y controles de fraude"),
            ("Responsabilidades y datos", "20 %", "asigna contratación, soporte, cobro y tratamiento de datos entre las partes"),
            ("Divulgación y ética", "25 %", "redacta divulgaciones visibles y rechaza recomendaciones con conflicto no declarado"),
        ],
        preguntas=[
            "¿Por qué el take rate real de un marketplace suele ser mayor que su comisión visible?",
            "¿Qué diferencia hay entre atribución e incrementalidad y por qué importa para pagar una comisión?",
            "¿Qué controles reducen el fraude de afiliados sin eliminar a los afiliados legítimos?",
            "¿En qué se diferencian un revendedor, un integrador, un agente y un marketplace de software en responsabilidad?",
            "¿Qué debe decir y dónde debe aparecer una divulgación de la relación comercial?",
            "¿Qué riesgos específicos agrega intermediar servicios profesionales respecto de intermediar productos?",
            "¿Qué decisiones sobre datos personales deben tomarse antes de transmitir una lista de referidos?",
        ],
        normas=["ley-19496", "ley-19628", "ley-21719"],
        refs=[("osterwalder-bmg", "patrones"), ("flint", "valor-canal"), ("cialdini", "autoridad"), ("porter", "excedente"), ("thaler", "sludge")],
    ),
    dict(
        n="06", slug="comisiones-margenes-honorarios-y-success-fees",
        titulo="Comisiones, márgenes, honorarios, retainers y success fees",
        nivel="3 · Operación", anfitriona="23.05", lab="02",
        pregunta="¿Cómo se debe pagar a quien intermedia para que le convenga hacer lo que también le conviene al cliente y a quien lo contrata, y cuánto necesita ganar para que su actividad sea sostenible?",
        tesis="La remuneración de un intermediario es un contrato de incentivos disfrazado de tarifa: define qué conducta se premia, qué riesgo se reparte y cuánto del resultado se comparte. Esta clase enseña las seis formas básicas de pagar (comisión fija, comisión porcentual, comisión escalonada, margen de intermediación, honorarios y retainers, y success fees), el cálculo de cada una con ejercicios reproducibles, y los incentivos que cada una crea, buenos y malos. La conclusión práctica es doble: no existe la forma de pago «correcta» sino la que alinea el interés de quien paga, de quien cobra y del cliente final; y todo plan debe probarse contra casos de borde antes de usarlo, porque los cambios de tramo y las reglas de devengo son los lugares donde se esconden los incentivos dañinos.",
        resultados=["calcular comisiones fijas, porcentuales, escalonadas marginales y retroactivas con casos de borde", "distinguir comisión, margen de intermediación, honorario, retainer y success fee por base de cálculo, riesgo y devengo", "estimar el punto de equilibrio y la probabilidad de éxito necesaria para que un esquema de honorarios variable sea rentable", "implementar un motor de comisiones reproducible y probarlo con pruebas automáticas", "detectar incentivos que premian conductas contrarias al interés del cliente y rediseñar el plan"],
        def_simple="Pagar a un intermediario es decidir qué se premia: el esfuerzo, el resultado o el volumen, y quién carga con el riesgo si no hay venta.",
        def_formal="La remuneración de un intermediario es el conjunto de reglas que determinan el monto, la base de cálculo, el momento de devengo y las condiciones de reversión de los pagos que recibe por su actividad. Se analiza como un problema de agencia: el pagador (principal) no observa por completo el esfuerzo ni las condiciones del intermediario (agente), por lo que diseña un contrato que reparte riesgo y alinea intereses, y cuyo costo de medición y de conductas oportunistas debe compararse con el beneficio de la alineación.",
        conceptos=[
            ("comisión fija", "monto invariable por operación concluida, independiente de su valor"),
            ("comisión porcentual", "porcentaje aplicado a una base definida: precio neto, margen o valor cobrado"),
            ("comisión escalonada", "porcentaje que varía según tramos de ventas, que puede aplicarse sólo al excedente (marginal) o a todo el volumen (retroactiva)"),
            ("margen de intermediación", "diferencia entre el precio al que el intermediario compra y el que vende, que remunera su capital y su riesgo"),
            ("honorario", "pago por tiempo, proyecto o servicio, independiente del resultado comercial"),
            ("retainer", "pago periódico que reserva capacidad o disponibilidad del intermediario durante un período"),
            ("success fee", "pago contingente a que ocurra un resultado definido, como la firma o el cobro de un contrato"),
            ("devengo", "momento en que nace el derecho a cobrar: firma, entrega, facturación o cobro efectivo"),
            ("reversión (clawback)", "devolución de comisiones cuando la venta se cancela, se devuelve o no se cobra"),
        ],
        fundamentos=[
            "Pagar a un tercero para que venda es delegar una parte del trabajo y una parte de la decisión. El que delega, el principal, no puede observar todo lo que el agente hace ni todo lo que el mercado le impide lograr, y el agente tiene intereses propios: cobrar más con menos esfuerzo, evitar riesgo, cuidar su relación con clientes. El costo de ese desajuste, medición más incentivos más pérdida residual, es el costo de agencia, y todo esquema de pago se evalúa por cuánto lo reduce. De ahí sale una regla de diseño: pagar por aquello que se quiere obtener, siempre que se pueda medir sin trampas, y compartir el riesgo con quien mejor pueda soportarlo.",
            "La elección entre pagar por conducta o por resultado depende de cuatro condiciones. Si la conducta es observable y el resultado depende de factores ajenos al agente, conviene pagar por horas o por actividad. Si el resultado es medible y depende sobre todo del esfuerzo del agente, conviene pagar por resultado. Si el agente es muy averso al riesgo, el pago por resultado puro exige una prima mayor para compensarlo. Si la tarea es repetitiva y programable, la conducta se controla con facilidad. Un intermediario independiente con muchos clientes diversifica el riesgo mejor que uno con un solo principal; un vendedor de un único producto ante un mercado volátil necesita una base fija. Las formas híbridas suelen ser el punto de equilibrio razonable.",
            "La comisión porcentual es la forma más usada y la más engañosa si no se define la base. Una comisión de 8 % puede aplicarse sobre el precio de lista, sobre el precio neto tras descuentos, sobre el margen bruto o sobre lo efectivamente cobrado. Cada base crea una conducta distinta: sobre el precio de lista, el agente puede otorgar descuentos que no le cuestan; sobre el margen, tiene interés en proteger el precio; sobre lo cobrado, se interesa en la calidad del cliente. También importa el devengo: si se paga a la firma, se fomenta cerrar sin importar el cumplimiento; si se paga al cobro, el agente soporta el riesgo de mora y puede preferir clientes de mejor perfil. Cada regla debe estar escrita antes de la primera venta.",
            "La comisión fija por operación tiene virtudes de simplicidad y claridad, y defectos de ceguera al valor: pagar lo mismo por una venta pequeña que por una grande lleva a privilegiar la que cuesta menos esfuerzo. Se emplea cuando las operaciones son homogéneas (apertura de una cuenta, derivación de un lead calificado) o cuando el objetivo es pagar por una acción verificable y no por el monto. Para evitar el efecto de volumen vacío, se combina con requisitos de calidad: el pago ocurre sólo si el cliente se mantiene activo durante un plazo, si el lead cumple criterios y si no hay cancelación. La comisión fija es la que más fácilmente se abusa cuando no existe una definición clara de qué es una operación válida.",
            "La comisión escalonada premia el volumen con tasas crecientes y se presenta de dos maneras que parecen iguales y no lo son. En la modalidad marginal, cada tramo aplica sólo al excedente sobre el umbral anterior; el pago crece de forma continua. En la modalidad retroactiva, al cruzar un umbral la nueva tasa se aplica a todo el volumen del período; el pago da un salto. Con retroactiva, la última venta que cruza el umbral vale muchas veces su monto, y el agente tiene un incentivo enorme a adelantar ventas, a comprometer descuentos y a forzar cierres al final del período. La marginal elimina el salto pero conserva el incentivo al volumen. Los aceleradores y los topes cambian el comportamiento al cierre del período y deben probarse antes de implementarse.",
            "El margen de intermediación es una forma distinta de ganar: el intermediario compra, asume el inventario y el riesgo de crédito y vende con un diferencial. Se mide como margen sobre el precio de venta (diferencial dividido por precio de venta) o como recargo sobre costo (diferencial dividido por costo), y debe distinguirse de una comisión, en la que el intermediario no es propietario ni asume el riesgo de la mercadería. Un corredor que compra a 80 y vende a 92 gana 12, un margen de 13,0 % sobre el precio de venta y un recargo de 15,0 % sobre el costo. Ese diferencial remunera capital, riesgo, logística y conocimiento. Cuando el cliente no sabe cuánto es, la transparencia es una decisión ética; cuando la regulación la exige, es una obligación.",
            "Los honorarios y los retainers pagan tiempo y disponibilidad. El honorario por hora o por proyecto da ingresos previsibles pero no alinea con el resultado y puede incentivar la extensión del trabajo; se corrige con alcances claros, entregables, topes y revisiones. El retainer reserva capacidad: el cliente paga una suma periódica para contar con el intermediario durante un plazo, sin que haya venta. Es razonable cuando el cliente demanda disponibilidad, conocimiento acumulado o exclusividad, y exige definir qué cubre (horas, reuniones, informes), qué no cubre y cómo se imputa contra otros pagos. Un retainer sin alcance es un cheque en blanco para una parte y una fuente de frustración para la otra, y la discusión posterior suele versar sobre qué estaba incluido.",
            "El success fee paga sólo si ocurre un hecho definido: la firma de un contrato, la adjudicación de una licitación, el cobro de una deuda, el cierre de una financiación. Alinea intereses con el pagador, porque el intermediario cobra si el cliente gana, y traslada el riesgo al intermediario, que debe cubrir con los casos exitosos el costo de los fallidos. Por eso es más caro en porcentaje que una comisión de cartera estable. Exige definir con precisión el evento, el valor sobre el cual se calcula, la duración de la exclusividad y la cola (si el pago se debe cuando el negocio se cierra luego del término por contactos originados durante el contrato). Un success fee mal definido produce disputas sobre causalidad, y uno muy alto puede inducir a cerrar a cualquier costo.",
            "Los esquemas de pago no existen en un vacío legal. La comisión mercantil y el mandato tienen reglas propias en el derecho comercial, que se enseñan en la clase 03 y se contrastan con el {n:codigo-comercio}; si la relación se parece a una dependencia, con subordinación, horario, exclusividad de hecho y control, el derecho laboral puede calificarla de otro modo que el contrato, y las remuneraciones variables forman parte de las reglas del {n:codigo-trabajo}. La calificación depende de los hechos y no del título que se le ponga. En productos financieros y seguros, la comisión puede tener reglas de divulgación y de conducta del intermediario. Todas estas restricciones se enseñan como condiciones de diseño y se derivan al programa de estudios jurídicos.",
            "Los incentivos inadecuados son la causa más frecuente de conductas dañinas en ventas. Cuotas inalcanzables empujan a mentir sobre el producto o a abrir clientes que no lo necesitan; premios sin reversión pagan ventas que se cancelan; metas de volumen debilitan el cuidado del precio; comisiones altas por un producto de baja conveniencia para el cliente inducen a recomendarlo siempre. El caso del banco Wells Fargo, sancionado por la agencia de protección financiera de Estados Unidos en 2016 por cuentas abiertas sin autorización en un entorno de metas de venta exigentes, ilustra lo que ocurre cuando la meta se persigue por encima del interés del cliente. Un plan se prueba preguntando: ¿qué haría una persona racional, sin escrúpulos, para maximizar su pago? Si eso daña al cliente, el plan está mal diseñado.",
        ],
        distinciones=[
            ("Comisión no es margen", "la comisión remunera una gestión por cuenta de otro sin propiedad de la mercadería; el margen remunera la reventa con capital y riesgo propios"),
            ("Margen sobre precio no es recargo sobre costo", "un diferencial de 12 sobre un precio de 92 es 13,0 % de margen y 15,0 % de recargo sobre el costo de 80"),
            ("Marginal no es retroactiva", "en la marginal cada tasa aplica sólo al tramo; en la retroactiva la tasa alcanzada rige sobre todo el volumen y genera saltos"),
            ("Retainer no es honorario por hora", "el retainer paga disponibilidad con alcance acordado; el honorario por hora paga tiempo efectivamente trabajado"),
            ("Success fee no es comisión", "el success fee depende de un evento definido y se pacta con riesgo para el intermediario; la comisión puede devengarse por operación o por cartera"),
            ("Devengo no es cobro", "el derecho a comisión puede nacer a la firma, pero el pago puede diferirse hasta el cobro efectivo del cliente"),
            ("Incentivo no es motivación", "el incentivo es la regla que alinea el pago con la conducta; la motivación es la disposición de la persona, y ninguna sustituye a la otra"),
        ],
        metodo=[
            "definir el resultado que se quiere premiar y la conducta que se quiere evitar, y escribir ambos en lenguaje verificable",
            "elegir la base de cálculo (precio neto, margen, cobro efectivo) y el momento de devengo",
            "elegir la forma de pago (fija, porcentual, escalonada, margen, honorario, retainer o success fee) según observabilidad, riesgo y control",
            "construir una hoja o un motor con las reglas y probarlo con casos de borde: justo antes y después de cada umbral, devoluciones, descuentos y cancelaciones",
            "simular a un agente que maximiza su pago sin escrúpulos y registrar qué conductas dañinas aparecen",
            "agregar controles: reversión, retención, topes, requisitos de calidad y auditoría de operaciones",
            "calcular el punto de equilibrio del intermediario y la probabilidad de éxito necesaria en esquemas contingentes",
            "documentar el plan por escrito, comunicar ejemplos numéricos y fijar fecha de revisión",
        ],
        matriz_intro="La forma de pago adecuada depende de qué se puede observar y de quién soporta mejor el riesgo. La matriz resume las combinaciones más comunes.",
        matriz=[
            ("Operaciones homogéneas con calidad verificable", "comisión fija con requisitos de calidad", "existe definición de operación válida y plazo de permanencia", "se premia el volumen vacío y se abren clientes sin necesidad"),
            ("Ventas de distinto valor y ciclo estable", "comisión porcentual sobre precio neto cobrado", "la base y el devengo están escritos", "descuentos excesivos o ventas que no se cobran"),
            ("Se busca estimular un salto de volumen", "escalonada marginal con tope y acelerador probado", "se simularon los bordes de cada tramo", "adelantar o diferir ventas al cierre del período"),
            ("El intermediario compra y vende con capital propio", "margen de intermediación declarado", "el diferencial cubre capital, riesgo y logística", "margen insuficiente o margen oculto al cliente"),
            ("Se requiere disponibilidad más que ventas inmediatas", "retainer con alcance y entregables", "se definen horas, informes y qué no cubre", "disputa sobre qué estaba incluido"),
            ("El resultado es discreto y valioso, con riesgo alto", "retainer reducido más success fee", "evento, base y cola definidos", "cierre forzado o disputa de causalidad"),
            ("La comisión empuja a recomendar un producto de baja conveniencia", "estructura neutra y revisión de conflicto", "se divulga el pago y se comparan alternativas", "daño al cliente y sanción regulatoria"),
        ],
        ejemplo=dict(
            enunciado="Datos sintéticos de Ruta Andina SpA. Un agente independiente vende suscripciones y contratos anuales de la plataforma y cobra una comisión escalonada sobre ventas netas del trimestre: 5 % hasta CLP 20.000.000; 8 % entre 20.000.001 y 50.000.000; 12 % sobre lo que exceda CLP 50.000.000 (modalidad marginal). Se compara con una versión retroactiva en la que la tasa del tramo alcanzado se aplica a todo el volumen. Se pide la comisión con ventas de CLP 49.000.000, 50.000.000, 50.100.000 y 60.000.000 en ambas modalidades.",
            pasos=[
                "Marginal con 60.000.000: 20.000.000 × 5 % = 1.000.000; 30.000.000 × 8 % = 2.400.000; 10.000.000 × 12 % = 1.200.000. Total 4.600.000, una tasa efectiva de 7,67 %.",
                "Retroactiva con 60.000.000: 60.000.000 × 12 % = 7.200.000. La diferencia con la marginal es 2.600.000.",
                "Marginal con 49.000.000: 1.000.000 + 29.000.000 × 8 % = 1.000.000 + 2.320.000 = 3.320.000. Retroactiva con 49.000.000 (tramo 2): 49.000.000 × 8 % = 3.920.000.",
                "Con 50.000.000 exactos: marginal 1.000.000 + 2.400.000 = 3.400.000; retroactiva 50.000.000 × 8 % = 4.000.000 (el tramo alcanzado sigue siendo el segundo).",
                "Con 50.100.000: marginal 3.400.000 + 100.000 × 12 % = 3.412.000, un aumento de 12.000 por 100.000 de ventas adicionales. Retroactiva 50.100.000 × 12 % = 6.012.000, un aumento de 2.012.000.",
                "Esa venta marginal de CLP 100.000 vale CLP 2.012.000 de comisión en la retroactiva: más de 20 veces su monto. Un agente racional adelantará ventas del trimestre siguiente, otorgará descuentos de hasta 2.000.000 o presionará un cierre dudoso para cruzar el umbral.",
                "En la modalidad marginal el incentivo a empujar existe, pero no hay salto: cada peso extra rinde la tasa del tramo.",
            ],
            resultado="La escalonada marginal cuesta 2.600.000 menos que la retroactiva con ventas de 60.000.000 y elimina el salto de 2.012.000 en el umbral. Si se desea premiar la retención del volumen alto, se aplica un acelerador sobre ventas cobradas y una reversión de comisión por cancelaciones en 90 días. Datos sintéticos.",
        ),
        ejemplo2=dict(
            enunciado="Un intermediario de servicios tecnológicos acompaña seis meses a un municipio en la contratación de licencias por CLP 90.000.000. Estima 150 horas de trabajo a un costo interno de CLP 20.000 por hora (CLP 3.000.000) y una probabilidad de éxito de 50 %. Evalúa tres esquemas. A: retainer de CLP 600.000 mensuales por seis meses, sin pago por éxito. B: retainer de CLP 250.000 mensuales más success fee de 2,5 % sobre el contrato. C: sólo success fee de 4 %. Se pide el ingreso esperado, el resultado esperado y la probabilidad de éxito necesaria para equilibrar en cada esquema.",
            pasos=[
                "Esquema A: ingreso 600.000 × 6 = 3.600.000 con certeza. Resultado = 3.600.000 − 3.000.000 = +600.000.",
                "Esquema B: retainer 250.000 × 6 = 1.500.000; success fee 2,5 % × 90.000.000 = 2.250.000. Ingreso si hay éxito: 3.750.000; si no, 1.500.000.",
                "Ingreso esperado de B: 1.500.000 + 0,5 × 2.250.000 = 2.625.000. Resultado esperado = 2.625.000 − 3.000.000 = −375.000.",
                "Esquema C: success fee 4 % × 90.000.000 = 3.600.000 si hay éxito, 0 si no. Ingreso esperado = 0,5 × 3.600.000 = 1.800.000. Resultado esperado = −1.200.000.",
                "Probabilidad de equilibrio en B: 1.500.000 + p × 2.250.000 = 3.000.000, luego p = 1.500.000 / 2.250.000 = 66,7 %.",
                "Probabilidad de equilibrio en C: p × 3.600.000 = 3.000.000, luego p = 83,3 %.",
                "Lectura del cliente: A es el más caro con certeza (3.600.000) pero no alinea al intermediario con el resultado; C sólo cuesta si hay éxito, pero a una tasa que un intermediario racional exigiría sólo si estima una probabilidad superior a 83 %.",
            ],
            resultado="Con una probabilidad real de 50 %, sólo A es rentable para el intermediario; B exige una probabilidad de 66,7 % y C de 83,3 %. Un success fee puro de 4 % es insostenible con 50 % de probabilidad: pierde 1.200.000 por caso esperado. La decisión razonable es negociar un retainer que cubra costos fijos más un success fee con tope y evento definido. Datos sintéticos.",
        ),
        codigo=dict(
            titulo="Motor de comisiones escalonadas: marginal frente a retroactiva",
            lenguaje="python",
            fuente='''TRAMOS = [(20_000_000, 0.05), (50_000_000, 0.08), (None, 0.12)]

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
    assert revertir(4_600_000, 10_000_000, 60_000_000) == 3_833_333''',
            explicacion="El motor implementa las dos modalidades y una reversión proporcional. Las aserciones fijan los casos de borde del ejemplo: el salto de 2.012.000 en la retroactiva frente a 12.000 en la marginal. La práctica correcta es escribir primero las pruebas de borde (justo antes, en y justo después de cada umbral), y luego el motor. Ese conjunto de pruebas es la mejor documentación de un plan de comisiones.",
        ),
        glosario=[
            ("comisión escalonada", "tiered commission", "comisión cuya tasa varía según tramos de ventas"),
            ("comisión retroactiva", "retroactive tier", "esquema en que la tasa alcanzada se aplica a todo el volumen"),
            ("margen de intermediación", "intermediation margin", "diferencia entre precio de compra y de venta del intermediario"),
            ("honorario", "fee", "pago por tiempo, proyecto o servicio sin relación directa con el resultado"),
            ("anticipo de disponibilidad", "retainer", "pago periódico que reserva capacidad o disponibilidad del intermediario"),
            ("honorario por éxito", "success fee", "pago contingente a un resultado definido"),
            ("reversión de comisión", "clawback", "devolución de una comisión cuando la venta se cancela o no se cobra"),
            ("costo de agencia", "agency cost", "pérdida que surge cuando el agente no actúa en el interés del principal"),
            ("riesgo moral", "moral hazard", "cambio de conducta de una parte cuando no soporta íntegramente las consecuencias de sus actos"),
        ],
        programas_hermanos=[
            ("finance-and-banking-evolution-program", "valor del dinero en el tiempo, costo de capital y valoración de flujos contingentes"),
            ("integral-legal-studies-program", "calificación de la relación mercantil o laboral, comisión mercantil y reglas de remuneración"),
            ("executive-leadership-founder-program", "diseño de incentivos, cultura de ventas y gobierno de las metas"),
        ],
        casos=[
            ("básico", "Un agente cobra 10 % sobre el precio de lista de un contrato anual. Para cerrar con rapidez ofrece 25 % de descuento, que sólo afecta el margen de la empresa.", "La base de cálculo premia el descuento porque no cuesta nada al agente. Se cambia a comisión sobre precio neto cobrado y se condiciona el descuento a una autorización según la política de precios."),
            ("intermedio", "El plan retroactivo de un equipo comercial provoca que en el último día del trimestre se cierren 12 contratos con descuento y condiciones laxas. En el trimestre siguiente, la cancelación se duplica.", "Se reemplaza por esquema marginal con acelerador sobre ventas cobradas y reversión a 90 días. Se miden cierres por día del trimestre y cancelación por cohorte para verificar que la conducta cambió."),
            ("avanzado", "Un intermediario de servicios cobra sólo success fee de 4 % y atiende 20 casos con probabilidad estimada de 40 %. Su costo por caso es CLP 2.800.000 y el contrato promedio vale CLP 70.000.000.", "El ingreso esperado por caso es 0,4 × 0,04 × 70.000.000 = 1.120.000, inferior al costo de 2.800.000. La probabilidad de equilibrio es 2.800.000 / 2.800.000 = 100 %: el esquema es inviable. Se negocia retainer, se mejora la selección de casos o se sube la tasa."),
            ("experto", "Un banco paga a ejecutivos de cuentas una comisión mayor por colocar una tarjeta con costos altos que por una alternativa más barata y conveniente para el cliente, y lanza una meta mensual de 40 colocaciones por persona.", "El incentivo premia lo que más rentabiliza al banco y no lo que más conviene al cliente, y la meta empuja a presionar. Se rediseña con comisión neutral entre alternativas comparables, requisito de comparación documentada, reversión por cancelaciones tempranas, auditoría de muestras y canal para que el ejecutivo rechace una colocación inconveniente sin penalización."),
        ],
        riesgos=[
            ("Jurídico", "Una comisión que oculta la relación laboral o que contradice las reglas de la comisión mercantil puede calificarse por los hechos; la remuneración variable y la exclusividad deben revisarse con el programa jurídico y el texto vigente del {n:codigo-trabajo} y del {n:codigo-comercio}."),
            ("Ético", "Un plan que premia vender lo que más paga y no lo que mejor conviene al cliente, o que castiga a quien rechaza una venta inconveniente, induce a engañar."),
            ("Comercial", "Una escala retroactiva o un pago por firma sin reversión generan descuentos, cierres forzados y cancelaciones que erosionan el margen y la calidad de la cartera."),
            ("Reputacional", "Un incidente por conductas inducidas por incentivos, como el que sancionó a un banco en 2016, daña a la organización completa y no sólo a quienes lo cometieron."),
            ("Financiero", "Un success fee puro con probabilidad real baja descapitaliza al intermediario; un retainer sin alcance crea pasivos de servicio no facturados."),
        ],
        ejercicios=[
            "Con el motor de la clase, calcula la comisión marginal y retroactiva para ventas de CLP 20.000.000, 20.000.001, 50.000.000 y 80.000.000. Explica cada salto.",
            "Un corredor compra a CLP 140.000 y vende a CLP 161.000. Calcula el margen sobre precio y el recargo sobre costo, y explica qué base usar al negociar con el cliente.",
            "Escribe cinco casos de prueba de borde para un plan de comisiones con reversión por cancelación en 60 días y devolución parcial.",
            "Para un servicio de CLP 40.000.000, calcula el success fee necesario para un costo interno de CLP 2.400.000 y probabilidad de éxito de 30 %, 50 % y 70 %.",
            "Compara honorario por hora, retainer y success fee para la preparación de una propuesta de licitación e indica el incentivo que crea cada uno.",
            "Simula a un agente que maximiza su pago sin escrúpulos en el plan retroactivo y lista cuatro conductas dañinas que aparecerían. Propone un control para cada una.",
            "Redacta una cláusula de devengo y de reversión de comisión para un contrato de agencia, con plazo, base y condiciones de retención.",
        ],
        errores=[
            ("Pagar comisión sobre el precio de lista", "Define la base como precio neto cobrado y exige autorización para los descuentos."),
            ("Usar escala retroactiva sin simular los bordes", "Prueba cada umbral y prefiere esquemas marginales con topes o aceleradores controlados."),
            ("Confundir margen sobre precio con recargo sobre costo", "Declara la base en cada negociación y en cada informe."),
            ("Fijar un retainer sin alcance", "Describe horas, entregables, informes, exclusiones e imputación contra otros pagos."),
            ("Aceptar un success fee sin evento ni cola definidos", "Escribe el evento, el valor base, la exclusividad y el plazo de cola."),
            ("Diseñar el plan sin pensar en cómo lo manipularía un agente sin escrúpulos", "Haz la simulación adversaria antes de lanzar y agrega controles y reversión."),
        ],
        rubrica=[
            ("Cálculo correcto", "30 %", "obtiene comisiones, márgenes y probabilidades de equilibrio con la base correcta y los bordes verificados"),
            ("Motor reproducible", "25 %", "el código y las pruebas reproducen los casos de borde y son legibles"),
            ("Análisis de incentivos", "25 %", "identifica conductas dañinas y propone controles proporcionados"),
            ("Marco jurídico y ético", "20 %", "distingue relación mercantil y laboral, declara la base legal a contrastar y rechaza premiar conductas contra el cliente"),
        ],
        preguntas=[
            "¿Qué problema de agencia resuelve un esquema de remuneración y cómo se mide su costo?",
            "¿Cuándo conviene pagar por conducta y cuándo por resultado?",
            "¿Por qué una escala retroactiva genera un incentivo a adelantar ventas al cierre del período?",
            "¿Qué diferencia hay entre una comisión y un margen de intermediación en propiedad, riesgo y transparencia?",
            "¿Qué debe definirse en un success fee para evitar disputas de causalidad?",
            "¿Qué prueba permite detectar un incentivo inadecuado antes de lanzar un plan?",
            "¿Cuándo una relación pactada como mercantil puede calificarse de otro modo y quién debe revisarlo?",
        ],
        normas=["codigo-comercio", "codigo-trabajo", "ley-19496"],
        refs=[("jensen-meckling", "costos-de-agencia"), ("eisenhardt-agency", "contrato-comportamiento-resultado"), ("zoltners", "incentivos"), ("zoltners", "aceleradores"), ("cfpb-wells-2016", "incentivos-y-cuentas-no-autorizadas")],
    ),
]
