# -*- coding: utf-8 -*-
"""Casos de decisión de la especialización de intermediación comercial.

Los seis primeros casos son sintéticos: describen a Ruta Andina SpA, a sus agentes, distribuidores,
proveedores y clientes ficticios, y ninguna cifra o hecho corresponde a una empresa real. El caso 07
es real y se limita a los hechos publicados por la autoridad. Los tokens `{n:clave}` se sustituyen
por la norma chilena enlazada a su texto.

Esquema de cada caso: n, slug, titulo, tipo, real, fuente, contexto, hechos, incertidumbres,
decisiones (tres, cada una con titulo, situacion, opciones[(opción, qué se hace, consecuencia)] y mejor),
calculo, criterio, riesgos, variantes y aprendizaje.
"""

CASOS = [
    dict(
        n="01", slug="disputa-de-comision-tras-terminar-una-agencia",
        titulo="Disputa de comisión tras terminar una agencia",
        tipo="conflicto contractual con un agente", real=False, fuente="",
        contexto=(
            "Tomás Barrientos, agente independiente ficticio, representó a Ruta Andina SpA en la zona sur durante tres años con un contrato "
            "de agencia no exclusivo, comisión de 20 % sobre el primer año de cada contrato anual de 1.200.000 y comisión de renovación de 5 %. "
            "Ruta Andina decidió terminar la agencia con el aviso de 30 días que establece el contrato, porque quiere atender la zona con un "
            "equipo propio. Veinte días después del término se activan tres contratos que Tomás había firmado durante la vigencia, y en los "
            "seis meses siguientes renuevan diez clientes de su cartera. Tomás reclama una liquidación por ambos conceptos y avisa que "
            "consultará a un abogado. El contrato dice que se comisionan «los contratos celebrados durante la vigencia», pero no dice nada sobre "
            "renovaciones posteriores al término. La gerencia comercial propone pagar «lo mínimo» y cerrar el tema; la gerencia de finanzas "
            "prefiere no abrir un precedente. Este caso se trabaja como decisión comercial y de relación con los agentes; la indemnización "
            "al término de una agencia y la interpretación del contrato corresponden al programa jurídico y a un abogado ({n:codigo-comercio})."
        ),
        hechos=[
            "El contrato de agencia es no exclusivo, con aviso de término de 30 días, y Ruta Andina lo respetó.",
            "Los tres contratos fueron firmados por los clientes durante la vigencia de la agencia; su activación y facturación ocurrió después.",
            "Cada contrato anual vale 1.200.000 y la comisión pactada del primer año es de 20 %, es decir 240.000 por contrato.",
            "Diez clientes de la cartera de Tomás renuevan en los seis meses posteriores al término, cada uno por 1.200.000.",
            "El contrato no regula las renovaciones posteriores al término ni define cuándo se devenga la comisión: si al firmar o al facturar.",
            "Ruta Andina ya reasignó la zona a un equipo propio que atiende a los clientes renovados.",
        ],
        incertidumbres=[
            "Si los tres contratos se firmaron realmente por gestión de Tomás o si el equipo interno intervino al final.",
            "Si los clientes renovados lo hacen por la relación que construyó Tomás o por el servicio actual de la empresa.",
            "Qué consideraría un tribunal respecto de una compensación por la clientela que Tomás formó, que se deja al programa jurídico.",
            "Si otros agentes, que observan el caso, ajustarán su conducta según cómo se resuelva.",
        ],
        decisiones=[
            dict(
                titulo="Los contratos firmados en vigencia",
                situacion="Los tres contratos activados después del término son el punto menos discutible: el contrato dice que se comisionan los celebrados durante la vigencia y la comisión se devenga por la celebración. La gerencia de finanzas propone retenerlos hasta que Tomás firme un finiquito completo.",
                opciones=[
                    ("A", "Pagar las tres comisiones de inmediato, con la liquidación desglosada", "Cumple el contrato, reduce el conflicto a lo realmente discutible y muestra buena fe a los demás agentes"),
                    ("B", "Retener el pago hasta que Tomás renuncie a cualquier reclamo", "Convierte una obligación clara en moneda de cambio; si se reclama, el pago deberá hacerse con costo y con peor prueba de buena fe"),
                    ("C", "Pagar la mitad y diferir el resto por «verificar» la gestión", "Introduce una duda que el contrato no autoriza y alimenta la sospecha de que se busca pagar menos"),
                ],
                mejor="La opción A. Lo que el contrato obliga se paga sin condicionarlo a otra cosa, con el desglose por contrato. La claridad en lo indiscutible es el mejor punto de partida para negociar lo discutible.",
            ),
            dict(
                titulo="Las renovaciones posteriores",
                situacion="La comisión de renovación por diez clientes sería de 600.000 si se pagara por completo, pero el contrato no regula qué ocurre después del término. Tomás sostiene que esos clientes los formó él. La gerencia afirma que no se debe nada.",
                opciones=[
                    ("A", "Negar toda comisión por renovación porque el contrato no la prevé", "Es defendible en lo literal, pero puede percibirse como aprovechamiento y empuja a la vía judicial con un riesgo superior al monto"),
                    ("B", "Ofrecer una comisión de transición por seis meses, decreciente, sin reconocer obligación", "Reconoce el vínculo, limita el monto y deja una regla que se puede replicar en los contratos futuros"),
                    ("C", "Pagar 100 % de la comisión de renovación de todos los clientes", "Zanja el conflicto, pero crea un precedente sin base contractual para los demás agentes"),
                ],
                mejor="La opción B. Una comisión de transición decreciente, ofrecida sin reconocimiento de obligación y con revisión jurídica previa, paga parte del valor de la cartera sin sentar precedente y se convierte en cláusula estándar.",
            ),
            dict(
                titulo="La regla para los contratos futuros",
                situacion="El caso mostró que el contrato estándar de agencia no define cuándo se devenga la comisión ni qué ocurre con las renovaciones. Hay otros ocho agentes con el mismo texto.",
                opciones=[
                    ("A", "No modificar los contratos para no alarmar a los agentes", "Deja la misma ambigüedad que produjo el conflicto y la repetirá"),
                    ("B", "Redactar una adenda que defina el devengo, la comisión de transición y la rendición de cuentas, y negociarla con cada agente", "Resuelve la ambigüedad con costo de gestión y mejora la confianza"),
                    ("C", "Imponer un contrato nuevo sin negociar y con efecto inmediato", "Resuelve el texto pero erosiona la relación y puede percibirse como abuso"),
                ],
                mejor="La opción B, con revisión jurídica de la adenda. La ambigüedad que no se corrige reaparece con otro agente y con otro monto.",
            ),
        ],
        calculo=(
            "Comisión por contratos firmados en vigencia: 3 × 240.000 = 720.000. Comisión de renovación si se pagara íntegra: 10 × 1.200.000 × 5 % = 600.000. "
            "El reclamo máximo de Tomás es, por tanto, 1.320.000. Una comisión de transición decreciente de 100 %, 75 % y 50 % sobre los tres primeros bimestres, "
            "aplicada a la mitad de los clientes que renuevan por relación directa (cinco), costaría 5 × 60.000 × promedio de 75 % = 225.000, un 17 % del reclamo máximo. "
            "El costo probable de una disputa formal, entre honorarios y tiempo de la gerencia, es de 2.500.000, es decir 1,9 veces el reclamo máximo. "
            "Pagar 720.000 de inmediato y ofrecer 225.000 de transición cuesta 945.000 y elimina el conflicto con una cifra inferior al costo esperado de litigar. "
            "Este cálculo orienta la decisión comercial y no sustituye la opinión de un abogado sobre lo que la ley y el contrato obligan."
        ),
        criterio=[
            "Prueba del contrato: ¿lo que se paga o se niega está respaldado por una cláusula, y la cláusula fue leída por quien la puede interpretar?",
            "Prueba de la liquidación: ¿puede el agente reproducir el cálculo con el desglose recibido?",
            "Prueba del precedente: ¿aceptaría la empresa que esta misma decisión se aplicara a los otros ocho agentes?",
            "Prueba del titular: ¿cómo se leería la decisión si el agente la contara en un grupo de agentes del rubro?",
        ],
        riesgos=[
            ("Jurídico", "La terminación de la agencia puede generar compensaciones que el contrato no menciona; se consulta a un abogado antes de ofrecer o negar y se revisa {n:codigo-comercio}."),
            ("Ético", "Retener una comisión debida como presión negociadora contradice el deber de buena fe hacia quien trabajó para la empresa."),
            ("Comercial", "La forma de cerrar una agencia influye en la capacidad de reclutar y retener a los demás agentes."),
            ("Reputacional", "Los agentes independientes comparten información; una liquidación opaca se difunde más rápido que una correcta."),
        ],
        variantes=[
            "El contrato sí regula las renovaciones y las limita a seis meses: ¿qué cambia en la decisión sobre la transición?",
            "El equipo interno había cerrado dos de los tres contratos: ¿cómo se documenta quién hizo qué?",
            "Tomás ya trabaja para un competidor y contacta a los clientes de la cartera: ¿qué parte de la conversación es comercial y cuál jurídica?",
        ],
        aprendizaje="Los conflictos de comisión rara vez nacen de mala fe: nacen de cláusulas que no dicen cuándo se devenga el pago ni qué pasa después del término. Se paga sin condiciones lo que el contrato obliga, se negocia con criterio lo que no, y se corrige el texto antes de que el siguiente agente repita el caso.",
    ),
    dict(
        n="02", slug="presion-por-vender-una-tarjeta-con-costos-poco-visibles",
        titulo="Presión por vender una tarjeta con costos poco visibles",
        tipo="incentivo que empuja a omitir costos", real=False, fuente="",
        contexto=(
            "Ruta Andina firmó un acuerdo de referidos con Banco Altiplano, un banco ficticio, para ofrecer una tarjeta empresarial a sus clientes talleres. "
            "Ruta Andina no emite la tarjeta ni evalúa el crédito: presenta al cliente y el banco decide. Recibe 15.000 por cada tarjeta activada y un bono "
            "trimestral de 600.000 si supera las 40 activaciones. El director comercial pide a su equipo que, en la página de referidos y en las llamadas, "
            "destaque «tarjeta sin costo de apertura» y «tres meses sin mantención» y que deje los detalles «para el contrato del banco». La mantención es "
            "de 4.900 mensuales a partir del cuarto mes, y el interés de las compras en cuotas o con saldo es de 2,2 % mensual. Una ejecutiva, Paula, advierte "
            "que varios clientes no entienden que la gratuidad es temporal y se lo plantea por escrito. Faltan seis semanas para cerrar el trimestre y el equipo lleva 31 activaciones. "
            "Este caso trata de comunicación y de incentivos; la regulación de las tarjetas y de los medios de pago se consulta en el programa de finanzas "
            "y en las normas aplicables ({n:ley-19496}, {n:ley-20009})."
        ),
        hechos=[
            "Ruta Andina presenta clientes al banco y cobra una comisión por activación; no concede el crédito ni fija sus condiciones.",
            "La mantención es de 4.900 mensuales desde el cuarto mes, y el interés sobre saldo es de 2,2 % mensual.",
            "El equipo lleva 31 activaciones de 40 y el bono trimestral de 600.000 se paga sólo al llegar a 40.",
            "El director pidió destacar la gratuidad inicial y diferir los detalles al contrato del banco.",
            "Paula expresó por escrito que clientes están confundiendo la gratuidad temporal con una tarjeta sin costo.",
            "No hay reclamos formales hasta ahora; sí tres consultas de clientes sobre «cuándo empieza a cobrarse».",
        ],
        incertidumbres=[
            "Cuántos de los 31 clientes que activaron entendieron el costo posterior a la promoción.",
            "Cuántas tarjetas se cerrarán antes de pagar la primera mantención y cómo reversará el banco las comisiones de referido.",
            "Si el banco revisa los guiones de sus referidores y qué responsabilidad le cabría a Ruta Andina por afirmaciones propias.",
            "Si el cliente promedio usará saldo revolvente y a qué costo.",
        ],
        decisiones=[
            dict(
                titulo="El mensaje de la página y de las llamadas",
                situacion="El mensaje destaca dos beneficios temporales y omite el costo permanente. Quedan seis semanas y el director insiste en que el cambio del texto reducirá las activaciones.",
                opciones=[
                    ("A", "Mantener el mensaje y remitir los costos al contrato del banco", "Maximiza activaciones a corto plazo y construye una expectativa errónea; el reclamo llegará con la primera mantención"),
                    ("B", "Rehacer el mensaje con la gratuidad marcada como temporal y el costo mensual y el interés visibles en el mismo lugar", "Reduce activaciones a corto plazo, pero produce clientes que saben lo que compran y baja el riesgo de reclamos"),
                    ("C", "Agregar una nota al pie con los costos y mantener el titular", "Cumple de forma nominal con un texto que el cliente no leerá; se interpreta como ocultamiento"),
                ],
                mejor="La opción B. Los costos permanentes se muestran con la misma visibilidad que los beneficios temporales y en el mismo lugar. Una nota al pie no corrige un titular que induce a error.",
            ),
            dict(
                titulo="La meta del trimestre",
                situacion="Con 31 activaciones, faltan 9 para el bono. Un jefe de zona propone ofrecer la tarjeta a clientes que no la pidieron y activarla por ellos «para ayudar a llegar».",
                opciones=[
                    ("A", "Activar tarjetas a nombre de clientes con su consentimiento verbal vago", "Cumple la meta con un riesgo alto de activaciones que el cliente no entendió ni quiso"),
                    ("B", "No forzar la meta: presentar la tarjeta sólo a clientes con necesidad identificada y aceptar que el bono puede no pagarse", "Preserva la integridad del proceso y expone al equipo a perder el bono"),
                    ("C", "Pedir al banco una prórroga de la meta por el cambio de mensaje", "Es legítimo, no compromete la conducta y puede resolver la presión sin alterar el proceso"),
                ],
                mejor="Las opciones B y C combinadas: se presenta sólo a quien la necesita y se pide la prórroga. La activación sin consentimiento informado es el camino hacia el incidente del caso 07.",
            ),
            dict(
                titulo="Los clientes ya activados",
                situacion="Hay 31 clientes que activaron con el mensaje antiguo, y algunos pueden creer que la tarjeta no tiene costo permanente.",
                opciones=[
                    ("A", "No hacer nada para no generar reclamos", "Deja a clientes con una expectativa errónea y desplaza el costo reputacional al futuro"),
                    ("B", "Enviar una aclaración con el costo mensual, el interés y cómo cerrar la tarjeta sin penalidad, y coordinarlo con el banco", "Reduce reclamos, reconoce el error de comunicación y mantiene la relación"),
                    ("C", "Ofrecer pagar la mantención del primer año de los clientes que reclamen", "Puede reparar el daño, pero no corrige el mensaje y crea una compensación que no escala"),
                ],
                mejor="La opción B, con aviso al banco y registro de a quiénes se informó y cuándo. La reparación individual de la opción C se reserva a los casos con perjuicio efectivo.",
            ),
        ],
        calculo=(
            "Ingreso para Ruta Andina: 15.000 por tarjeta, por lo que las 31 activaciones dejan 465.000 y llegar a 40 sumaría 135.000 más el bono de 600.000. "
            "Las nueve activaciones que faltan valen, entonces, 735.000 por 9 clientes, es decir 81.667 por cliente adicional: un incentivo marginal fuerte, y por eso peligroso. "
            "Costo para un cliente típico en el primer año: nueve meses de mantención a 4.900 son 44.100; con un saldo promedio de 500.000 sobre el que se pague interés, "
            "2,2 % mensual por 12 meses son 132.000, y el total anual llega a 176.100. Esa cifra, y no «tres meses sin mantención», es lo que el cliente necesita ver. "
            "Si el 20 % de los clientes reclama y cada reclamo cuesta tres horas de gestión a 12.000 la hora, el costo de 8 reclamos de un grupo de 40 es de 288.000, "
            "sin contar el daño a la relación con el banco. El ingreso adicional del bono se consume si la forma de lograrlo genera más de unos 20 reclamos."
        ),
        criterio=[
            "Prueba del cliente informado: ¿podría el cliente decir cuánto pagará el año siguiente sin leer el contrato?",
            "Prueba de la visibilidad: ¿los costos permanentes aparecen con la misma visibilidad que los beneficios temporales?",
            "Prueba del incentivo: ¿sigue siendo correcta la conducta del equipo si el bono se pierde?",
            "Prueba de la reversión: ¿qué ocurre con la comisión si el cliente cierra la tarjeta antes de pagar la primera mantención?",
        ],
        riesgos=[
            ("Jurídico", "Las reglas de publicidad e información al consumidor aplican al mensaje de quien presenta el producto ({n:ley-19496}); la regulación de los medios de pago es materia del programa de finanzas ({n:ley-20009})."),
            ("Ético", "Destacar la gratuidad temporal y diferir el costo permanente induce a una decisión que el cliente no habría tomado con la información completa."),
            ("Comercial", "Un bono por volumen sin control de calidad premia a los vendedores que omiten costos."),
            ("Reputacional", "Los clientes asocian la tarjeta a quien la ofreció y no al banco que la emite; el reclamo recae primero en Ruta Andina."),
        ],
        variantes=[
            "El banco aprueba el guion con los costos omitidos: ¿cambia la responsabilidad de Ruta Andina?",
            "El director condiciona el bono del equipo comercial a las activaciones: ¿cómo se rediseña el incentivo?",
            "Paula no hubiera escrito su advertencia: ¿qué sistema de revisión detectaría el problema?",
        ],
        aprendizaje="La omisión de costos permanentes casi nunca se decide como mentira: se decide como énfasis. La defensa es mostrar el costo total anual junto al beneficio, diseñar incentivos que no premien el volumen a cualquier precio y escuchar a quien levanta la mano antes de que el reclamo llegue.",
    ),
    dict(
        n="03", slug="conflicto-de-canal-entre-distribuidor-y-venta-directa",
        titulo="Conflicto de canal entre distribuidor y venta directa",
        tipo="conflicto de canal", real=False, fuente="",
        contexto=(
            "Repuestos Quillota Ltda., distribuidor ficticio de Ruta Andina en la región de Valparaíso, vende 40.000.000 al año a precio de lista, con un margen de 25 % "
            "sobre el precio de lista. Ruta Andina recibe el 75 % de la lista y su costo de producto equivale al 45 % de la lista, de modo que su contribución por esa venta es de 30 % de la lista. "
            "Red Taller Norte, una cadena de 18 locales con casa matriz en Quillota, pide a Ruta Andina una compra directa por 12.000.000 de lista al año, con un servicio de 10 % de la lista "
            "por atención directa. El distribuidor se entera por un cliente común y escribe que «si se vende directo en mi zona, retiro la línea». El contrato de distribución no es exclusivo por escrito, "
            "aunque Ruta Andina prometió verbalmente respetar la zona. Quien lleva la cuenta directa, Rodrigo, necesita el cierre para su meta, y Ruta Andina quiere probar el canal directo en 2026. "
            "Este caso trata de gobierno del canal; la interpretación de pactos verbales y la libre competencia corresponden al programa jurídico."
        ),
        hechos=[
            "El distribuidor vende 40.000.000 de lista al año en la zona, con un margen de 25 % sobre el precio de lista.",
            "Ruta Andina recibe 75 % de la lista, tiene un costo de producto de 45 % y obtiene una contribución de 30 % de la lista en el canal distribuidor.",
            "La compra directa de Red Taller Norte sería de 12.000.000 de lista, con un costo de servicio directo de 10 % de la lista.",
            "El contrato no es exclusivo por escrito, y existe una promesa verbal de respetar la zona.",
            "El distribuidor amenazó con retirar la línea y se enteró por un cliente común, no por Ruta Andina.",
            "La cadena tiene su casa matriz en la zona del distribuidor y locales en otras regiones.",
        ],
        incertidumbres=[
            "Qué parte de las compras de la cadena el distribuidor ya atiende y qué parte sería realmente nueva.",
            "Si el distribuidor cumplirá su amenaza o la usa para negociar.",
            "Si la cadena aceptaría comprar a través del distribuidor con un servicio equivalente.",
            "Qué costo tendría reemplazar al distribuidor y cuánto tardaría.",
        ],
        decisiones=[
            dict(
                titulo="La respuesta a la solicitud de la cadena",
                situacion="Rodrigo debe responder a la cadena esta semana. Puede cerrar directo, derivar al distribuidor o proponer una estructura intermedia.",
                opciones=[
                    ("A", "Cerrar la venta directa sin avisar al distribuidor", "Maximiza el margen del trato y rompe la promesa verbal; probablemente se pierde la línea"),
                    ("B", "Derivar el cliente al distribuidor sin condiciones", "Respeta la zona, pero puede perder al cliente si el distribuidor no lo atiende como una cuenta nacional"),
                    ("C", "Tratar a la cadena como cuenta nacional con reglas escritas: venta directa y una comisión de cobertura al distribuidor por los locales de su zona", "Protege la relación y el cliente, pero exige reglas y reduce el margen del trato"),
                ],
                mejor="La opción C. Las cuentas que cruzan zonas se gobiernan con una regla de cuenta nacional escrita, comunicada antes de la venta y con compensación para quien pierde la exclusividad práctica.",
            ),
            dict(
                titulo="La conversación con el distribuidor",
                situacion="El distribuidor está molesto y amenaza con retirar la línea. Ruta Andina debe hablarle antes de que lo haga.",
                opciones=[
                    ("A", "Negar que existe el trato directo y ganar tiempo", "Si se descubre, destruye la confianza que queda"),
                    ("B", "Informar la estructura propuesta, el porcentaje de cobertura y las reglas para casos futuros, y pedir su opinión", "Reconoce la falta de aviso, abre negociación y mantiene la relación"),
                    ("C", "Anunciar la decisión como un hecho consumado", "Evita la conversación, pero se percibe como falta de respeto y acelera la salida"),
                ],
                mejor="La opción B. El distribuidor tolera perder margen si se le informa y se le compensa, pero no tolera enterarse por un tercero.",
            ),
            dict(
                titulo="El reglamento del canal",
                situacion="El conflicto muestra que no existen reglas escritas sobre cuentas nacionales, precios, registro de oportunidades y exclusividad de zona.",
                opciones=[
                    ("A", "Resolver cada caso a medida que ocurra", "Cada conflicto se vuelve una negociación nueva y las promesas verbales se acumulan"),
                    ("B", "Redactar un reglamento del canal con registro de cuentas, reglas de cuenta nacional, precios mínimos y compensación, y firmarlo con los distribuidores", "Reduce los conflictos futuros y exige una conversación que algunos distribuidores no querrán"),
                    ("C", "Dar a cada distribuidor exclusividad total en su zona", "Elimina el conflicto de zona, pero cierra la posibilidad de cuentas nacionales y de ventas directas"),
                ],
                mejor="La opción B, con revisión jurídica. El conflicto de canal no se evita con buenas intenciones sino con reglas de precio, territorio y cuenta registradas antes de que aparezca el cliente.",
            ),
        ],
        calculo=(
            "Contribución del canal distribuidor: 40.000.000 × 30 % = 12.000.000. Si la venta de 12.000.000 de la cadena pasara por el distribuidor, la contribución de Ruta Andina sería 12.000.000 × 30 % = 3.600.000. "
            "Vendida directo, la contribución es 12.000.000 × (100 % − 45 % − 10 %) = 12.000.000 × 45 % = 5.400.000. La ganancia de ir directo es 1.800.000. "
            "Si el distribuidor retira la línea y Ruta Andina pierde su contribución de 12.000.000, la venta directa conviene sólo si la probabilidad de retiro es inferior a 1.800.000 / 12.000.000 = 15 %. "
            "Una comisión de cobertura de 8 % sobre la venta directa de 12.000.000 cuesta 960.000 y deja una ganancia neta de 840.000 respecto del canal distribuidor. "
            "Con una probabilidad de retiro, aun con la compensación, de 5 %, la pérdida esperada es 600.000, y la ganancia esperada neta es 240.000: positiva pero estrecha, lo que dice que la decisión se justifica sobre todo por la relación con la cadena y por la regla futura, no por el margen."
        ),
        criterio=[
            "Prueba de la regla escrita: ¿existe un documento que diga qué cuentas se atienden directo y cuáles por distribuidor?",
            "Prueba del aviso: ¿se entera el distribuidor por Ruta Andina antes que por un tercero?",
            "Prueba de la compensación: ¿quien cede la exclusividad práctica recibe algo proporcional al valor cedido?",
            "Prueba de la reversibilidad: ¿qué costo tendría volver al estado anterior si la prueba directa sale mal?",
        ],
        riesgos=[
            ("Jurídico", "La promesa verbal de respetar una zona puede producir obligaciones; las condiciones de distribución y de competencia se revisan con el programa jurídico."),
            ("Ético", "Decir al distribuidor algo distinto de lo que se hace con la cadena es falta de lealtad con quien invierte en la marca."),
            ("Comercial", "Perder al distribuidor tiene un costo de reemplazo y de tiempo que supera la ganancia del trato."),
            ("Reputacional", "Los demás distribuidores observan cómo se trata a uno de ellos antes de decidir cuánto invertir en la línea."),
        ],
        variantes=[
            "La cadena exige un precio inferior al que pagaría vía distribuidor: ¿qué regla de precio mínimo lo cubre?",
            "El distribuidor ya vendía a la cadena 4.000.000 de lista: ¿cómo cambia la compensación?",
            "Un competidor ofrece al distribuidor su línea con exclusividad: ¿cómo evalúa Ruta Andina la amenaza?",
        ],
        aprendizaje="El conflicto de canal es un problema de gobierno, no de simpatía: se previene con registro de cuentas, reglas de cuenta nacional y compensación, y se maneja con transparencia. Un trato que rinde 1.800.000 puede costar 12.000.000 si se ejecuta sin avisar.",
    ),
    dict(
        n="04", slug="representacion-de-proveedor-extranjero-con-exclusividad-dudosa",
        titulo="Representación de proveedor extranjero con exclusividad territorial dudosa",
        tipo="riesgo de representación internacional", real=False, fuente="",
        contexto=(
            "Valle Sagrado Packaging S.A.C., proveedor ficticio de envases en Perú, propone a Ruta Andina ser su representante exclusivo en Chile por 24 meses, con una comisión de 6 % sobre el valor FOB de las ventas. "
            "Ruta Andina estima ventas de 250.000 dólares FOB el primer año, para lo cual debe invertir 6.000.000 de pesos en ferias, muestras y viajes (3.000.000, 1.500.000 y 1.500.000). "
            "En la diligencia previa, Ruta Andina descubre que una importadora de Valparaíso, Importadora Pacífico, compra al proveedor y que el proveedor vende también a través de una plataforma en línea con despacho a Chile. "
            "El proveedor responde que «la exclusividad es para las ventas que usted genere», sin precisar cuáles son. Además, el contrato propuesto es un documento en inglés regido por la ley del país del proveedor. "
            "Ruta Andina quiere cerrar antes de una feria nacional que ocurre en seis semanas. Este caso trata de la decisión comercial; la ley aplicable, la validez de las cláusulas y los efectos aduaneros se consultan al programa jurídico y a un agente de aduanas, y los Incoterms y la compraventa internacional se estudian en la clase 09."
        ),
        hechos=[
            "El proveedor ofrece exclusividad por 24 meses para Chile con una comisión de 6 % sobre FOB.",
            "La inversión inicial estimada es de 6.000.000 de pesos y las ventas esperadas son de 250.000 dólares FOB el primer año.",
            "Importadora Pacífico ya compra al proveedor y existe una plataforma en línea que despacha a Chile.",
            "El proveedor limita la exclusividad a «las ventas que usted genere», sin definirlas.",
            "El contrato está en inglés y se rige por la ley del país del proveedor.",
            "La feria nacional ocurre en seis semanas y exige confirmar el stand.",
        ],
        incertidumbres=[
            "Qué volumen compra Importadora Pacífico y si lo hace bajo un contrato con exclusividad previa.",
            "Qué parte de las ventas en línea podría reasignarse al representante.",
            "Si el proveedor tiene capacidad de entrega para el volumen proyectado.",
            "Qué costos y qué requisitos aplica a los envases la normativa nacional vigente.",
        ],
        decisiones=[
            dict(
                titulo="La definición de exclusividad",
                situacion="El proveedor ofrece una exclusividad ambigua. Ruta Andina debe decidir si firma, exige precisión o desiste.",
                opciones=[
                    ("A", "Firmar antes de la feria y aclarar después", "Asegura la feria y entrega la aclaración al momento en que se tiene menos poder de negociación"),
                    ("B", "Exigir una definición escrita de territorio, canales incluidos los en línea, clientes existentes y comisión sobre ventas a cuentas previas", "Retrasa el cierre, pero fija lo que se invierte a proteger"),
                    ("C", "Aceptar la exclusividad ambigua con una comisión mayor", "Compensa el riesgo con un porcentaje sin resolver quién vende dentro del territorio"),
                ],
                mejor="La opción B. La exclusividad vale por lo que excluye: si el contrato no dice qué canales y qué clientes están dentro, la comisión mayor no compensa la inversión.",
            ),
            dict(
                titulo="La inversión previa a la firma",
                situacion="La feria exige pagar el stand ahora, 3.000.000, antes de tener el contrato definitivo.",
                opciones=[
                    ("A", "Pagar el stand y confiar en la relación", "Compromete dinero antes de tener derechos"),
                    ("B", "Pactar un acuerdo preliminar con la exclusividad provisional, la comisión sobre cualquier venta en Chile durante la feria y el reembolso proporcional del stand si no se firma", "Protege parte de la inversión y mide la seriedad del proveedor"),
                    ("C", "No ir a la feria", "Evita el riesgo, pero pierde la oportunidad de validar demanda"),
                ],
                mejor="La opción B. Un acuerdo preliminar corto y claro, revisado por un abogado, es mejor que invertir sobre un compromiso verbal o desistir sin probar el mercado.",
            ),
            dict(
                titulo="La ley aplicable y la salida",
                situacion="El contrato se rige por la ley del proveedor, con arbitraje en su país y sin cláusula de compensación al término.",
                opciones=[
                    ("A", "Aceptar el contrato tal como está", "Deja una disputa potencial en una jurisdicción lejana y costosa"),
                    ("B", "Negociar ley y foro neutros o la del representante, una cláusula de aviso y una compensación por la clientela formada", "Aumenta el costo de negociar, pero equilibra el riesgo"),
                    ("C", "Aceptar el contrato y contratar un seguro de crédito", "No resuelve la desigualdad del contrato y se enfoca en un riesgo distinto"),
                ],
                mejor="La opción B, con abogado especializado en comercio internacional. Si el proveedor no acepta ninguna de estas condiciones, esa respuesta también es información para decidir.",
            ),
        ],
        calculo=(
            "Comisión esperada con exclusividad real: 250.000 dólares × 6 % = 15.000 dólares; a 950 pesos por dólar son 14.250.000. Con la inversión de 6.000.000, el resultado del primer año es 8.250.000. "
            "Si las ventas directas del proveedor y de Importadora Pacífico reducen en 40 % las ventas atribuibles al representante, las ventas bajan a 150.000 dólares, la comisión a 9.000 dólares, es decir 8.550.000 pesos, y el resultado a 2.550.000. "
            "La ambigüedad en la exclusividad cuesta, entonces, 5.700.000 pesos en el primer año, equivalentes a 95 % de la inversión. "
            "Si además hay una probabilidad de 30 % de que el proveedor no tenga capacidad de entrega y las ventas sean cero, el valor esperado del primer año con la exclusividad ambigua sería 0,7 × 2.550.000 + 0,3 × (−6.000.000) = −15.000: apenas cero. "
            "Una exclusividad definida y verificable, con capacidad confirmada, tiene un valor esperado de 0,7 × 8.250.000 − 0,3 × 6.000.000 = 3.975.000. La diferencia, 3.990.000, es lo que justifica retrasar el cierre y pagar un abogado."
        ),
        criterio=[
            "Prueba del territorio: ¿el contrato dice qué canales, qué clientes y qué volúmenes están dentro y cuáles fuera?",
            "Prueba de la inversión: ¿está cubierta, al menos en parte, si el proveedor no cumple o el contrato no se firma?",
            "Prueba de la salida: ¿qué recibe el representante si el proveedor termina la relación cuando el mercado ya existe?",
            "Prueba de la capacidad: ¿ha verificado Ruta Andina que el proveedor puede cumplir el volumen y los plazos?",
        ],
        riesgos=[
            ("Jurídico", "La ley aplicable, el foro y las compensaciones al término de la representación se determinan con asesoría especializada; el texto de la CISG y de los Incoterms se estudia en la clase 09."),
            ("Ético", "Prometer a clientes en Chile exclusividad o precio sin tener el derecho de ofrecerla los lleva a decidir sobre información incompleta."),
            ("Comercial", "Una exclusividad ambigua permite que el proveedor venda por otros canales mientras el representante financia el desarrollo del mercado."),
            ("Reputacional", "Un representante que promueve un producto que luego no llega pierde credibilidad ante sus clientes."),
        ],
        variantes=[
            "El proveedor acepta la exclusividad pero con una meta mínima de compra de 400.000 dólares: ¿qué probabilidad de cumplimiento exige la decisión?",
            "Importadora Pacífico tiene un contrato previo con exclusividad en Valparaíso: ¿se puede estructurar una subrepresentación?",
            "La normativa chilena exige un requisito adicional para los envases: ¿quién asume el costo de adecuarlos?",
        ],
        aprendizaje="La exclusividad es un derecho con un territorio y un canal definidos, no una promesa de buena voluntad. Quien invierte en un mercado antes de definirla paga el desarrollo que otro cosechará, y la diligencia previa vale más que la velocidad de cierre.",
    ),
    dict(
        n="05", slug="intermediacion-de-servicios-tecnologicos-con-recomendacion-pagada",
        titulo="Intermediación de servicios tecnológicos con recomendación pagada",
        tipo="conflicto de interés en recomendación", real=False, fuente="",
        contexto=(
            "Clínica Dental Sonrisa Sur, cliente ficticio de Ruta Andina, pide ayuda para elegir un servicio de ciberseguridad y respaldo de sus fichas clínicas. "
            "Ruta Andina tiene acuerdos de referidos con dos proveedores: ProtegeNet, de 4.800.000 al año, que mantiene los datos en un centro ubicado en Chile y paga una comisión de 18 % del primer año; "
            "y SeguraPyme, de 3.900.000 al año, que almacena los datos en el extranjero y paga una comisión de 8 %. Los requisitos de la clínica incluyen un contrato que obligue al proveedor a notificar incidentes y que permita saber dónde están los datos. "
            "El jefe de cuentas, Álvaro, propone recomendar ProtegeNet y, además, ofrecer un servicio de implementación de Ruta Andina por 1.500.000 «para asegurar que quede bien instalado», sin mencionar los acuerdos de referido. "
            "La responsable de cumplimiento, Daniela, pide que se declare la comisión y que se separe la recomendación del proveedor de la venta de servicios propios. "
            "Los datos de salud son un tipo de dato que merece protección reforzada; la regulación de datos personales se consulta en el programa jurídico ({n:ley-19628}, {n:ley-21719})."
        ),
        hechos=[
            "ProtegeNet cuesta 4.800.000 al año, almacena los datos en Chile y paga 18 % de comisión por el primer año.",
            "SeguraPyme cuesta 3.900.000 al año, almacena los datos en el extranjero y paga 8 %.",
            "El cliente exige notificación contractual de incidentes y conocer la ubicación de los datos.",
            "Ruta Andina ofrece además una implementación propia de 1.500.000.",
            "La propuesta inicial de Álvaro no menciona los acuerdos de referido.",
            "Los datos en cuestión son fichas clínicas, datos personales sensibles.",
        ],
        incertidumbres=[
            "Si SeguraPyme aceptaría contractualmente almacenar los datos en Chile o notificar incidentes con plazos precisos.",
            "Si la implementación de Ruta Andina es necesaria o el proveedor la incluye gratis.",
            "Cómo entenderá el cliente la relación comercial entre Ruta Andina y los proveedores.",
            "Qué responsabilidad asumiría Ruta Andina si el proveedor recomendado sufre un incidente.",
        ],
        decisiones=[
            dict(
                titulo="Qué proveedor recomendar",
                situacion="ProtegeNet cumple los requisitos y paga la mayor comisión, mientras SeguraPyme es más barato pero no cumple dos requisitos. La coincidencia entre el mejor ajuste y la mayor comisión puede parecer una justificación conveniente.",
                opciones=[
                    ("A", "Recomendar ProtegeNet sin mencionar la comisión, porque cumple", "Es la recomendación correcta con una comunicación incompleta: si el cliente descubre la comisión, la sospecha invalida la recomendación"),
                    ("B", "Recomendar ProtegeNet, declarar la comisión y las alternativas consideradas, y mostrar la comparación con los requisitos", "Mantiene la recomendación y la vuelve verificable"),
                    ("C", "Recomendar SeguraPyme por tener la menor comisión, para evitar toda sospecha", "Sacrifica el interés del cliente por una apariencia: contradice los requisitos que el cliente definió"),
                ],
                mejor="La opción B. La neutralidad no consiste en recomendar al proveedor que paga menos sino en recomendar al que mejor sirve al cliente y declarar lo que se gana.",
            ),
            dict(
                titulo="El servicio de implementación propio",
                situacion="Ruta Andina quiere vender además la implementación. Eso la convierte en intermediaria y en proveedora del mismo proyecto.",
                opciones=[
                    ("A", "Incluirlo en el paquete sin separar los precios", "Oculta cuánto cobra el proveedor por la implementación y cuánto Ruta Andina"),
                    ("B", "Ofrecerlo como servicio separado, con precio propio, alternativa de contratar al proveedor y declaración del conflicto", "Permite al cliente comparar y decidir"),
                    ("C", "No ofrecerlo para evitar el conflicto", "Elimina el riesgo, pero puede privar al cliente de una opción útil"),
                ],
                mejor="La opción B. El conflicto no se elimina, se hace visible, y el cliente conserva la opción de contratar la implementación con el proveedor.",
            ),
            dict(
                titulo="El incidente posterior",
                situacion="Seis meses después, ProtegeNet notifica a la clínica un incidente que expuso una parte de los respaldos. La clínica pregunta a Ruta Andina por qué lo recomendó.",
                opciones=[
                    ("A", "Responder que Ruta Andina sólo recomendó y no responde por el servicio", "Es defendible si la propuesta lo dijo, pero se percibe como lavarse las manos"),
                    ("B", "Acompañar a la clínica en la gestión del incidente, mostrar la diligencia previa realizada y revisar la relación con el proveedor", "Asume el rol de intermediario que importa después de la venta"),
                    ("C", "Retirar la recomendación pública del proveedor sin explicar", "Parece una reacción defensiva y no ayuda a la clínica"),
                ],
                mejor="La opción B, con la propuesta original que dice qué hace Ruta Andina y qué no. La claridad inicial sobre el alcance protege tanto como el acompañamiento posterior.",
            ),
        ],
        calculo=(
            "Comisión sobre el primer año: ProtegeNet, 18 % × 4.800.000 = 864.000; SeguraPyme, 8 % × 3.900.000 = 312.000. La diferencia de comisión es 552.000 a favor de recomendar ProtegeNet, que es el tamaño del conflicto. "
            "La diferencia de precio para el cliente es 900.000 anuales a favor de SeguraPyme. Un cliente que valore en más de 900.000 al año el cumplimiento de sus dos requisitos —datos en Chile y notificación de incidentes— tiene una razón para preferir ProtegeNet; si no los valorara, el ahorro justificaría el otro proveedor. "
            "Ese umbral de 900.000 es el criterio que debe mostrar la propuesta, no la comisión. La implementación propia de 1.500.000 suma al ingreso de Ruta Andina 864.000 + 1.500.000 = 2.364.000 en el primer año, frente a una factura de 4.800.000 del proveedor: "
            "la fracción que Ruta Andina captura del gasto total del cliente (6.300.000) es de 37,5 %, un porcentaje que el cliente tiene derecho a conocer."
        ),
        criterio=[
            "Prueba de la declaración: ¿sabe el cliente cuánto cobra Ruta Andina por recomendar y por implementar?",
            "Prueba de los requisitos: ¿la recomendación se explica por los requisitos del cliente y no por la comisión?",
            "Prueba de la alternativa: ¿se mostró al cliente la opción más barata y por qué se descartó?",
            "Prueba del alcance: ¿dice la propuesta qué responsabilidad asume y cuál no?",
        ],
        riesgos=[
            ("Jurídico", "Los datos de salud y su transferencia al extranjero tienen reglas específicas; el programa jurídico y {n:ley-21719} orientan el tratamiento y se contrastan con el texto vigente."),
            ("Ético", "Recomendar cobrando comisión sin decirlo, aunque la recomendación sea correcta, quiebra la confianza en cualquier recomendación futura."),
            ("Comercial", "Combinar referido e implementación puede aumentar el ingreso por cliente y aumentar también el riesgo de reclamo."),
            ("Reputacional", "Un incidente del proveedor recomendado se atribuye al intermediario si éste fue presentado como experto neutral."),
        ],
        variantes=[
            "SeguraPyme acepta almacenar en Chile y notificar incidentes: ¿cambia la recomendación y qué hacer con la comisión menor?",
            "La clínica pide que Ruta Andina sea responsable del servicio completo: ¿se convierte en proveedor y cómo se cobra?",
            "El proveedor ofrece pagar a Ruta Andina una comisión recurrente anual: ¿cómo afecta a la recomendación en las renovaciones?",
        ],
        aprendizaje="Una recomendación pagada puede ser correcta y aun así deshonesta si oculta el pago. La integridad se demuestra con requisitos del cliente, comparación visible y comisión declarada, y se pone a prueba cuando la mejor opción es también la mejor pagada.",
    ),
    dict(
        n="06", slug="rechazo-responsable-de-una-venta-de-credito-inadecuada",
        titulo="Rechazo responsable de una venta de crédito inadecuada",
        tipo="rechazo responsable de una venta", real=False, fuente="",
        contexto=(
            "Ignacio, agente colaborador ficticio de Banco Altiplano, atiende a Panadería Los Cerros, un negocio de barrio cuyas ventas han caído en seis meses. La dueña pide 12.000.000 a 36 meses «para ponerse al día con proveedores y renovar el horno», con una tasa de 1,6 % mensual. "
            "El negocio tiene un flujo libre mensual de 900.000 antes de pagar deudas y ya paga cuotas de 380.000 por dos créditos vigentes. El agente cobra 1,5 % del monto colocado y recibiría un bono de 600.000 si llega a diez créditos en el trimestre; lleva nueve y faltan tres semanas para cerrar. "
            "La política del banco fija que la suma de cuotas no supere 60 % del flujo libre declarado. La dueña insiste: «si no me presta usted, me prestan en otro lado, y a una tasa peor». "
            "Ignacio sabe que el crédito sería aprobado por un sistema que no verifica bien el flujo libre. Este caso trata de la decisión del vendedor ante un conflicto de interés y de presión; la evaluación de crédito y la regulación bancaria corresponden al programa de finanzas ({n:ley-19496})."
        ),
        hechos=[
            "La solicitud es de 12.000.000 a 36 meses con tasa de 1,6 % mensual.",
            "El flujo libre mensual declarado es de 900.000 y las cuotas vigentes suman 380.000.",
            "La política del banco limita las cuotas totales a 60 % del flujo libre.",
            "El agente cobra 1,5 % del monto y un bono de 600.000 si llega a diez créditos en el trimestre; lleva nueve.",
            "Las ventas del negocio han caído durante seis meses.",
            "El sistema de aprobación podría aceptar la solicitud con los datos declarados.",
        ],
        incertidumbres=[
            "Si la caída de ventas es transitoria o refleja un cambio de fondo en el barrio.",
            "Si el horno nuevo mejoraría la rentabilidad o sólo reemplaza uno que aún funciona.",
            "Si la dueña dice la verdad al afirmar que otro prestamista le ofrecería peores condiciones.",
            "Si existe una alternativa de menor monto y plazo que resuelva la deuda con proveedores sin desbordar la capacidad de pago.",
        ],
        decisiones=[
            dict(
                titulo="La decisión sobre el crédito solicitado",
                situacion="El cálculo muestra una cuota de 441.087 que, sumada a las vigentes, supera con holgura el límite. El sistema lo aprobaría y el agente tiene un bono en juego.",
                opciones=[
                    ("A", "Enviar la solicitud porque el sistema la aprobaría", "Cumple el trámite, confía en un control que sabe imperfecto y expone a la dueña a un sobreendeudamiento previsible"),
                    ("B", "No ofrecer el crédito solicitado, explicar el cálculo y registrar el conflicto de interés", "Pierde la comisión y el bono, protege a la clienta y respeta la política"),
                    ("C", "Reducir los gastos declarados de la clienta para que el cálculo cuadre", "Es manipulación de datos y puede constituir una falta grave"),
                ],
                mejor="La opción B. El control del sistema no sustituye la responsabilidad del vendedor de conocer lo que sabe. Alterar datos para que una venta cuadre es la conducta que el caso 07 documenta.",
            ),
            dict(
                titulo="La alternativa y el mensaje a la clienta",
                situacion="La clienta está angustiada. El agente puede ofrecer una alternativa de menor monto o simplemente rechazar.",
                opciones=[
                    ("A", "Ofrecer 4.350.000 como máximo dentro del límite y explicar el costo total y los riesgos", "Respeta la política, pero puede resolver sólo parte del problema y el agente debe verificar que el monto sirve de verdad"),
                    ("B", "Rechazar sin explicación para evitar discutir", "Es expeditivo y deja a la clienta sin información ni camino"),
                    ("C", "Ofrecer 12.000.000 a 60 meses para bajar la cuota", "Cumple el límite aparente y multiplica el costo total, traslada el problema al futuro"),
                ],
                mejor="La opción A, siempre que el monto menor resuelva una necesidad real y se acompañe de derivación a orientación sobre reprogramación de las deudas vigentes. Si no la resuelve, la respuesta honesta es no ofrecer ningún crédito.",
            ),
            dict(
                titulo="El bono y el control interno",
                situacion="Si Ignacio pierde el bono por una decisión correcta, el sistema de incentivos lo castiga por actuar bien.",
                opciones=[
                    ("A", "Aceptar la pérdida en silencio", "El incentivo seguirá premiando a quien vende sin mirar"),
                    ("B", "Informar a cumplimiento del caso y proponer que el bono incluya un indicador de calidad de cartera y de ventas rechazadas con razón documentada", "Corrige el diseño y protege a los demás"),
                    ("C", "Pedir que le reconozcan el bono por «esfuerzo»", "Rompe la lógica del incentivo y no corrige el problema de fondo"),
                ],
                mejor="La opción B. Un rechazo documentado debe ser parte de un buen indicador; si el sistema sólo premia colocar, el vendedor honesto paga el costo de actuar bien.",
            ),
        ],
        calculo=(
            "Cuota del crédito de 12.000.000 a 36 meses al 1,6 % mensual: 441.087. Cuotas totales con los créditos vigentes: 380.000 + 441.087 = 821.087, que equivalen a 91,2 % del flujo libre de 900.000. "
            "El límite de 60 % es de 540.000 y deja un margen de 160.000 sobre las cuotas vigentes. Con ese margen, el monto máximo a 36 meses es 160.000 / 441.087 × 12.000.000, es decir unos 4.350.000. "
            "El costo total del crédito pedido es 441.087 × 36 = 15.879.118, de los cuales 3.879.118 son intereses. Para el agente, la comisión por colocar es de 180.000 y el bono de 600.000, un total de 780.000 que se pierde al rechazar. "
            "Para la clienta, aceptar significaría destinar 91 % de su flujo libre a deudas, con un margen de 79.000 mensuales para cualquier imprevisto: una caída adicional de 9 % del flujo la haría caer en mora. "
            "La decisión se evalúa por ese riesgo y no por el valor que la comisión perdida tiene para el vendedor."
        ),
        criterio=[
            "Prueba de la capacidad: ¿cabe la cuota dentro del límite de la política con los datos verdaderos?",
            "Prueba del conflicto: ¿se registró cuánto gana el vendedor y se separó de la decisión?",
            "Prueba de la explicación: ¿entiende la clienta por qué no se le ofrece lo que pidió y qué puede hacer?",
            "Prueba del incentivo: ¿el sistema habría premiado una decisión distinta de la tomada?",
        ],
        riesgos=[
            ("Jurídico", "Manipular los datos declarados por una clienta para que un crédito sea aprobado puede constituir una infracción grave; los deberes de información al consumidor se consultan en {n:ley-19496}."),
            ("Ético", "Vender un producto que se sabe que la persona no podrá pagar viola el deber de actuar en su interés, aun cuando exista un consentimiento formal."),
            ("Comercial", "La mora de una cartera colocada sin criterio cuesta más al banco que la venta que no se hizo."),
            ("Reputacional", "Un negocio de barrio que quiebra por una deuda no recomendable se transforma en una historia pública sobre el agente que la vendió."),
        ],
        variantes=[
            "La clienta ofrece como garantía su vivienda: ¿qué cambia en la responsabilidad del vendedor?",
            "El flujo libre real es de 1.300.000 según un documento nuevo: ¿cómo se verifica antes de recalcular?",
            "La clienta pide que se haga el crédito a nombre de su hijo: ¿qué conducta corresponde y a quién se informa?",
        ],
        aprendizaje="Rechazar una venta es parte del oficio y no un fracaso: se hace con cálculo, con registro y con respeto. El sistema que sólo premia colocar convierte la integridad en un costo personal, y por eso la corrección del incentivo es parte de la decisión.",
    ),
    dict(
        n="07", slug="wells-fargo-cfpb-2016-incentivos-y-cuentas-no-autorizadas",
        titulo="Wells Fargo y la CFPB (2016): incentivos de venta y cuentas posiblemente no autorizadas",
        tipo="caso real verificado", real=True,
        fuente=(
            "Consumer Financial Protection Bureau, comunicado de prensa y orden de consentimiento sobre Wells Fargo Bank, N.A., 8 de septiembre de 2016, "
            "publicados en consumerfinance.gov; acciones coordinadas de la Office of the Comptroller of the Currency y de la Fiscalía de la Ciudad y el Condado de Los Ángeles."
        ),
        contexto=(
            "El 8 de septiembre de 2016, el Consumer Financial Protection Bureau (CFPB) de Estados Unidos anunció una orden de consentimiento con Wells Fargo Bank por una práctica de ventas "
            "en que empleados abrieron cuentas de depósito y solicitudes de tarjeta de crédito sin la autorización de los clientes, y movieron fondos entre cuentas para simular actividad. "
            "La acción se coordinó con la Office of the Comptroller of the Currency (OCC) y con la Fiscalía de la Ciudad y el Condado de Los Ángeles. Según la autoridad, la práctica respondía en parte a las metas de venta cruzada y a la compensación por incentivos que presionaban a los empleados. "
            "Este caso se incluye porque ilustra, con hechos publicados por un regulador, lo que ocurre cuando los incentivos de venta se desconectan del interés del cliente y los controles no lo detectan. "
            "La descripción se limita a lo informado por la autoridad en 2016; investigaciones y acciones posteriores ampliaron la información y las cifras, y deben consultarse en fuentes actuales antes de citar un dato. "
            "Este caso no juzga a personas individuales y no sustituye el análisis jurídico de la orden."
        ),
        hechos=[
            "El 8 de septiembre de 2016 la CFPB, la OCC y la Fiscalía de la Ciudad y el Condado de Los Ángeles anunciaron acciones contra Wells Fargo.",
            "Las sanciones fueron de 100 millones de dólares a la CFPB, 35 millones a la OCC y 50 millones a la Ciudad y el Condado de Los Ángeles; las páginas oficiales no informan un total, pero la suma es 185 millones.",
            "Según la CFPB, empleados abrieron cuentas de depósito y solicitudes de tarjeta de crédito sin consentimiento de los clientes, y transfirieron fondos entre cuentas sin autorización.",
            "La autoridad informó, según un análisis del propio banco, de unos 1,5 millones de cuentas de depósito y de unas 565.000 solicitudes de tarjeta de crédito posiblemente no autorizadas.",
            "La orden incluyó reembolsos a los clientes por los cargos que pudieron haber sufrido, que se esperaba sumaran al menos 2,5 millones de dólares.",
        ],
        incertidumbres=[
            "Las cifras de cuentas y de personas afectadas informadas en 2016 pueden haber sido revisadas después; el caso no debe citarse con esos números sin verificar la fuente más reciente.",
            "En qué medida el diseño de metas e incentivos, y en qué medida la conducta individual, explican cada caso: la orden describe prácticas, no motivos personales.",
            "Cuánto del daño real a los clientes consistió en cargos y cuánto en efectos sobre su historial crediticio y su confianza.",
            "Si las medidas posteriores del banco, como los cambios en la compensación, han producido una mejora duradera.",
        ],
        decisiones=[
            dict(
                titulo="El diseño de la meta",
                situacion="Quien diseña metas de venta cruzada para una red de sucursales debe decidir cómo medir el éxito, en un entorno donde el empleado individual enfrenta presión por cumplir.",
                opciones=[
                    ("A", "Medir el éxito por el número de productos por cliente y premiar el volumen", "Es simple de medir y empuja a abrir productos que el cliente no necesita ni pidió; la conducta indeseada se vuelve la forma más barata de cumplir"),
                    ("B", "Medir la utilización real, la permanencia del producto y los reclamos, y condicionar el incentivo a esos indicadores", "Es más difícil de medir y alinea el incentivo con el interés del cliente"),
                    ("C", "Mantener la meta de volumen y agregar una advertencia ética en el manual", "Declara un valor sin cambiar la conducta que el incentivo premia"),
                ],
                mejor="La opción B. Una meta de volumen sin indicadores de calidad convierte el cumplimiento en el camino de menor resistencia hacia la conducta no deseada; las advertencias en el manual no la contrarrestan.",
            ),
            dict(
                titulo="La señal que se oye antes del escándalo",
                situacion="Hay empleados que renuncian o denuncian por estas prácticas, líneas de denuncia y clientes que reclaman. Quien dirige el área debe decidir qué hace con la señal.",
                opciones=[
                    ("A", "Tratar cada caso como una falta individual y despedir a la persona", "Soluciona cada caso sin interrogar el sistema que los produce, y la práctica se repite"),
                    ("B", "Tratar los casos como señal de diseño: revisar metas, supervisión y canales de denuncia, y proteger a quienes denuncian", "Cuesta más y permite corregir la causa"),
                    ("C", "Reducir la visibilidad del problema para evitar daño reputacional", "Aumenta el riesgo regulatorio y reputacional cuando se conozca"),
                ],
                mejor="La opción B. La acción individual es necesaria pero insuficiente cuando la misma conducta aparece en miles de casos: la repetición es evidencia de un problema de sistema.",
            ),
            dict(
                titulo="La respuesta frente a los clientes",
                situacion="Se descubre que clientes tienen productos que no pidieron. Hay que decidir cómo se les informa y repara.",
                opciones=[
                    ("A", "Cerrar los productos en silencio", "Evita el contacto, pero deja al cliente sin saber qué ocurrió ni qué efectos tuvo"),
                    ("B", "Informar a los afectados, reembolsar los cargos y corregir los registros", "Repara el daño verificable y respeta al cliente"),
                    ("C", "Esperar el reclamo individual", "Traslada la carga a quien no sabe que fue afectado"),
                ],
                mejor="La opción B. Cuando el daño se produjo por una práctica sistemática, la reparación proactiva reconoce a los clientes como las personas a quienes se debe servir.",
            ),
        ],
        calculo=(
            "Las cifras de la acción de 2016, tal como las informó la autoridad, permiten tres cálculos simples y siempre ilustrativos. Primero, la multa total: 100 + 35 + 50 = 185 millones de dólares, de los cuales la CFPB cobró 54 %. "
            "Segundo, el orden de magnitud de los productos posiblemente no autorizados: 1,5 millones de cuentas más 565.000 solicitudes son unos 2,07 millones de productos, de modo que la multa total equivale a unos 90 dólares por producto posiblemente no autorizado. "
            "Tercero, el reembolso esperado de al menos 2,5 millones de dólares equivale a 1,4 % de la multa total: la reparación económica a los clientes fue pequeña frente a la sanción, lo que sugiere que el daño directo medido en cargos era reducido y que el daño principal fue de confianza y de proceso. "
            "Estos cálculos son simplificaciones sobre cifras que pueden haber sido revisadas después, y su único propósito es mostrar la forma de razonar: ¿cuál es el costo regulatorio de una práctica comparado con el beneficio comercial que se buscaba con ella? "
            "Para Ruta Andina, la lección práctica es calcular, antes de fijar una meta, cuántas conductas indeseadas serían necesarias para cumplirla y cuánto costaría detectarlas."
        ),
        criterio=[
            "Prueba del consentimiento: ¿puede demostrarse, para cada producto vendido, que el cliente lo pidió o lo aceptó con información suficiente?",
            "Prueba de la meta: ¿se puede cumplir la meta sin que ningún cliente tenga un producto que no necesita?",
            "Prueba de la señal: ¿existe un canal para que un empleado reporte presión indebida sin perder su trabajo?",
            "Prueba de la reparación: ¿se informó a los afectados antes de que lo hiciera la autoridad?",
        ],
        riesgos=[
            ("Jurídico", "La apertura de productos sin consentimiento puede constituir una práctica abusiva; en Chile se consultan las normas de protección del consumidor ({n:ley-19496}) y de datos personales ({n:ley-19628}), contrastadas con su texto vigente."),
            ("Ético", "Un incentivo que se cumple más fácil engañando que sirviendo transfiere al empleado un dilema que la organización debió resolver al diseñarlo."),
            ("Comercial", "Los productos vendidos sin necesidad no generan ingresos sostenibles y sí multas, reembolsos y pérdida de clientes."),
            ("Reputacional", "La confianza en un banco es su activo principal; una práctica que la vulnera tiene un efecto que supera la sanción económica."),
        ],
        variantes=[
            "Aplica el caso a Ruta Andina: ¿qué meta de su área comercial se puede cumplir más fácil con una conducta indeseada que con una buena?",
            "El área de cumplimiento propone auditar una muestra de ventas: ¿qué tamaño y qué frecuencia son razonables y quién reporta?",
            "Un empleado denuncia presión de su jefe: ¿cómo debería responder la dirección y qué evidencia debe conservarse?",
        ],
        aprendizaje="Este caso enseña que el incentivo es una instrucción: lo que se mide y se premia es lo que se hace. Cuando la meta sólo puede cumplirse con una conducta que perjudica al cliente, el problema no es la ética del empleado sino el diseño del sistema, y corregirlo es una decisión de dirección.",
    ),

    dict(
        n="08", slug="la-polar-repactaciones-unilaterales-2011",
        titulo="La Polar 2011: repactaciones unilaterales y malas prácticas en la venta de crédito",
        tipo="Caso real de venta de crédito al consumo y gobierno de incentivos",
        real=True,
        fuente="Sernac, https://sernac.cl/portal/604/w3-article-5616.html; CMF (ex SVS), comunicado del 11 de septiembre de 2012, https://cmfchile.cl/portal/prensa/615/articles-12329_doc_pdf.pdf",
        contexto=(
            "En 2011, una de las mayores cadenas de tiendas por departamento de Chile, que financiaba una parte importante de sus ventas con una tarjeta de crédito propia, quedó en el centro de una crisis cuando miles de clientes denunciaron que sus deudas habían sido repactadas sin que ellos lo hubieran aceptado. "
            "El caso es útil para esta especialización por una razón precisa: muestra qué ocurre cuando la venta de un producto financiero se mide por su volumen y no por su calidad, y cuando nadie en la cadena comercial tiene el mandato ni el incentivo de detener una práctica que mejora la cifra del trimestre. "
            "Los hechos que siguen provienen de comunicados del Servicio Nacional del Consumidor (Sernac) y de la entonces Superintendencia de Valores y Seguros (hoy Comisión para el Mercado Financiero, CMF). El caso no juzga a personas individuales más allá de lo que esas autoridades resolvieron, y no sustituye el análisis jurídico de las resoluciones."
        ),
        hechos=[
            "El 2 de junio de 2011 el Sernac presentó una demanda colectiva ante el 1.er Juzgado Civil de Santiago: los consumidores reclamaban repactaciones de deuda que nunca habían aceptado, con cuotas y montos fijados por la empresa.",
            "Según el Sernac, el Servicio recibía reclamos masivos desde el año anterior; algunos clientes se enteraban por cartas de cobranza o por aparecer en DICOM, y algunos decían haber recibido más de diez repactaciones por una misma deuda.",
            "Antes de la demanda hubo una mediación colectiva en que la empresa propuso revertir las repactaciones y cargos, retirarlos de DICOM, ofrecer un nuevo plan de pago y entregar un cupón de compra de dos mil pesos.",
            "Una auditoría externa exigida por el Sernac concluyó que la empresa no cumplió de forma satisfactoria ni en plazo y que siguió con las malas prácticas.",
            "El 9 de junio de 2011 la empresa reconoció, mediante un hecho esencial, malas prácticas en el manejo y la contabilización de su cartera de créditos.",
            "La Superintendencia de Valores y Seguros formuló cargos el 13 de julio de 2011 contra 18 ex directores y ejecutivos, la auditora externa y un socio de ésta; el 26 de julio, contra 8 ejecutivos más, y el 11 de noviembre, contra las clasificadoras de riesgo.",
            "El 9 de marzo de 2012 la Superintendencia sancionó a 22 ex directores y ejecutivos, a la auditora y a un socio; el 22 de junio de 2012 sancionó a las dos clasificadoras de riesgo.",
            "El 11 de septiembre de 2012 la Superintendencia multó con 3.500 UF a un ex gerente general interino y con 1.000 UF a un ex gerente corporativo de finanzas; al primero le atribuyó una conducta «singularmente y en extremo negligente», sin acreditar malicia.",
        ],
        incertidumbres=[
            "El comunicado de la Superintendencia trata de la contabilización de la cartera y de los deberes de los ejecutivos; las repactaciones unilaterales son la parte que investigó el Sernac. Conviene no mezclar ambas líneas.",
            "Qué proporción de las repactaciones fue unilateral y cuántos clientes resultaron afectados: el material oficial citado no entrega una cifra única y no debe completarse con cifras de prensa sin contrastarlas.",
            "Cómo se distribuyó la responsabilidad entre el diseño comercial del producto, la presión por cumplir metas y las decisiones individuales: las resoluciones describen conductas y sanciones, no motivaciones.",
        ],
        decisiones=[
            dict(
                titulo="La señal de reclamos masivos",
                situacion="Eres gerente comercial del crédito de la cadena y el área de atención al cliente te informa que los reclamos por repactaciones crecen mes a mes; algunos clientes dicen no haber aceptado nada. El indicador de cartera repactada, en cambio, mejora tus resultados trimestrales.",
                opciones=[
                    ("A. Esperar", "Mantener la práctica mientras no haya una instrucción formal de la autoridad", "La señal crece sin dueño y la empresa pierde la ventaja de corregir antes de ser obligada"),
                    ("B. Auditar una muestra", "Revisar de forma independiente una muestra de repactaciones y contrastarla con el registro de consentimiento del cliente", "Se obtiene evidencia antes de que otros la obtengan; puede empeorar el indicador del trimestre"),
                    ("C. Cambiar el mensaje", "Entrenar a atención al cliente para responder con un guion que contenga los reclamos", "Reduce el ruido de corto plazo y oculta el problema de proceso"),
                ],
                mejor="B. Es la única opción que produce evidencia y devuelve el dilema a quien puede resolverlo. El costo visible es un indicador peor; el costo de no hacerlo es que la verificación la hará un tercero, con las consecuencias del caso.",
            ),
            dict(
                titulo="El esquema de metas",
                situacion="La auditoría muestra que el bono de las sucursales depende de la cartera al día, y que una repactación 'normaliza' la deuda en el indicador. Debes decidir si mantienes el esquema, lo ajustas o lo eliminas.",
                opciones=[
                    ("A. Mantener y reforzar controles", "Dejar la meta y agregar un control posterior sobre las repactaciones", "El incentivo sigue empujando en la dirección equivocada y el control combate el síntoma"),
                    ("B. Rediseñar la meta", "Medir cartera al día sólo con consentimiento registrado, y sumar un contrapeso por reclamos y reversiones", "Alinea el incentivo con el cliente y baja el indicador de corto plazo"),
                    ("C. Eliminar toda meta de cartera", "Suspender la meta mientras se revisa el sistema", "Evita la conducta indeseada pero deja sin dirección al equipo y no resuelve el diseño"),
                ],
                mejor="B. El problema no es medir cartera, sino medirla sin el consentimiento del cliente y sin contrapeso. Rediseñar la meta corrige la causa; eliminarla la esquiva.",
            ),
            dict(
                titulo="Qué se comunica a los clientes y a la autoridad",
                situacion="La empresa debe decidir cómo informar a los clientes afectados y qué decir a los reguladores mientras se establece el alcance del problema.",
                opciones=[
                    ("A. Esperar a conocer el alcance completo", "No comunicar hasta tener cifras cerradas", "Se retrasa la corrección para los afectados y se parece al encubrimiento"),
                    ("B. Informar lo confirmado y reparar", "Comunicar los hechos confirmados, revertir las repactaciones cuestionadas y retirar los registros de morosidad asociados", "Protege primero a las personas afectadas; reconoce el problema con costo inmediato"),
                    ("C. Compensar con un beneficio comercial", "Ofrecer un cupón de compra sin reconocer el problema", "Se percibe como una forma de comprar silencio y no repara el perjuicio"),
                ],
                mejor="B. La reparación verificable —revertir, retirar registros y ofrecer un plan de pago— precede a cualquier gesto comercial; un cupón sin reconocimiento ni reparación agrava la desconfianza.",
            ),
        ],
        calculo=(
            "Un ejercicio ilustrativo, con cifras sintéticas, para medir qué esconde un indicador de cartera repactada. Una sucursal tiene 1.000 cuentas morosas y repacta 400. Si su indicador de 'cartera al día' sube de 60 % a 100 % de las 400, parece una mejora de 40 puntos sobre ese tramo. "
            "Si 150 de esas 400 repactaciones no tienen consentimiento registrado, la mejora legítima es de 250 cuentas, no de 400, y las 150 restantes son un pasivo de reclamos y reversiones. Una meta bien diseñada mide 250 y descuenta 150, de modo que repactar sin consentimiento nunca mejore la cifra de la sucursal."
        ),
        criterio=[
            "Prueba del consentimiento: ¿puede mostrarse, para cada venta o repactación, la aceptación del cliente?",
            "Prueba del incentivo: ¿es la meta más fácil de cumplir sirviendo al cliente o engañándolo?",
            "Prueba de la señal: ¿quién es el dueño de los reclamos y qué umbral lo obliga a escalar?",
            "Prueba de la reparación: ¿se repara antes de comunicar un gesto comercial?",
        ],
        riesgos=[
            ("Jurídico", "Modificar condiciones de una deuda sin aceptación del consumidor y cobrar por ellas puede vulnerar las normas de protección del consumidor ({n:ley-19496}) y expone a demandas colectivas; la responsabilidad de directores y ejecutivos se rige por la normativa de sociedades anónimas y de mercado de valores ({n:ley-18045}). Contrasta el texto vigente."),
            ("Ético", "Cobrar una deuda que el cliente no aceptó, y que la empresa fijó, traslada al cliente el costo de una meta interna."),
            ("Comercial", "Un indicador de cartera mejorado por repactaciones sin consentimiento oculta pérdidas que reaparecen como reversiones, reclamos y pérdida de clientes."),
            ("Reputacional", "Cuando el reconocimiento de malas prácticas llega por un hecho esencial y no por iniciativa de la empresa, la confianza de clientes, inversionistas y reguladores se deteriora en conjunto."),
        ],
        variantes=[
            "Aplica el caso a Ruta Andina: ¿qué indicador de su venta financiada podría mejorar sin que el cliente lo sepa?",
            "Diseña un registro de consentimiento para repactaciones por teléfono: qué se graba, quién lo revisa y cuánto se conserva.",
            "Calcula con tus propias cifras la diferencia entre mejora legítima y mejora aparente de un indicador de cartera.",
        ],
        aprendizaje="Este caso enseña que un producto financiero vendido con metas de volumen y sin control de consentimiento transforma el indicador comercial en una fuente de pasivos. La salida no es más discurso de ética, sino un diseño de meta que haga más fácil servir al cliente que engañarlo, una señal con dueño y una reparación que preceda al gesto comercial.",
    ),
]
