# -*- coding: utf-8 -*-
"""Clases 10–12 de la especialización de intermediación comercial y venta especializada.

Aplicaciones sectoriales (productos financieros y bancarios), venta consultiva financiera y
ética y cumplimiento operativo. Todo dato de Ruta Andina SpA es sintético.
"""

CLASES_D = [
    dict(
        n="10", slug="productos-financieros-y-bancarios-comunicacion-clara",
        titulo="Productos financieros y bancarios: comunicación clara de costos, riesgos y condiciones",
        nivel="4 · Sectores y regulación", anfitriona="24.12", lab="06",
        pregunta="¿Qué debe entender un cliente sobre costo, riesgo, plazo y restricciones de un producto financiero antes de firmar, y cómo se asegura quien lo comercializa de haberlo comunicado de verdad?",
        tesis="Vender un producto financiero no es lo mismo que vender cualquier otro. El producto es una promesa de largo plazo cuyo precio real casi nunca coincide con el precio que se anuncia, porque el costo vive en comisiones, plazos, seguros asociados, condiciones de salida y escenarios que el cliente no ve en el momento de la venta. Esta clase enseña la parte comercial de nueve familias de productos: qué es cada una, qué características debe comunicar quien la ofrece y qué ficha de divulgación protege al cliente y al propio vendedor. No enseña finanzas: la teoría de tasas, riesgo, valoración y regulación bancaria se remite al programa finance-and-banking-evolution-program, y el régimen jurídico a integral-legal-studies-program. Aquí se aprende a decir con claridad lo que el producto cuesta, lo que puede salir mal y lo que el cliente no podrá hacer.",
        resultados=["describir a nivel comercial nueve familias de productos financieros y bancarios sin confundirlas con asesoría", "elaborar una ficha de divulgación con costo total, comisiones, plazo, garantías, exclusiones, riesgo de pérdida y condiciones de salida", "calcular el costo total y la tasa equivalente anual de un crédito de consumo sintético y explicar la diferencia con la tasa anunciada", "identificar tres afirmaciones que convierten una venta en comercialización engañosa", "derivar al programa hermano o a un profesional autorizado toda pregunta que exceda el rol de comercializador"],
        def_simple="Comunicar con claridad un producto financiero es contarle al cliente, con palabras que entienda y antes de que firme, cuánto le va a costar de verdad, qué puede perder, qué no podrá hacer y qué pasa si algo sale mal.",
        def_formal="La comunicación clara de un producto financiero es el conjunto de informaciones verificables sobre costo total, características, riesgos, restricciones y condiciones contractuales que el comercializador entrega al cliente en forma comprensible, comparable y oportuna, de modo que la decisión de contratar sea informada. Se evalúa por su completitud (cubre todos los atributos relevantes), su exactitud (coincide con el contrato) y su comprensibilidad (el cliente puede reexplicarla con sus palabras), y es distinta de la asesoría financiera, que recomienda qué producto conviene a un cliente concreto y está sujeta a requisitos de autorización.",
        conceptos=[
            ("producto financiero", "contrato que traslada dinero, riesgo o servicios de pago en el tiempo; su valor depende de condiciones, no solo de la tasa"),
            ("costo total", "suma de todo lo que el cliente paga durante la vida del producto: capital devuelto, intereses, comisiones, gastos, seguros y penalidades"),
            ("tasa efectiva anual equivalente", "tasa anual que resume el costo financiero incluyendo cargos periódicos; en Chile se informa como carga anual equivalente (CAE), cuyo método oficial se contrasta con la norma vigente"),
            ("exclusión", "evento o condición que el contrato deja fuera de la cobertura, en seguros y garantías; es la letra que más sorprende"),
            ("riesgo de pérdida", "posibilidad de recibir menos de lo aportado, propia de fondos e instrumentos de inversión; no existe en un depósito a plazo bajo las condiciones normales de su garantía"),
            ("ficha de divulgación", "documento breve y estandarizado que presenta costo, riesgo, plazo, restricciones y salida de un producto para que el cliente lo compare"),
            ("penalidad", "cargo por incumplir o abandonar el contrato antes de tiempo: prepago, mora, rescate anticipado, cierre de cuenta"),
            ("venta atada", "condicionar la contratación de un producto a la de otro, práctica que exige divulgación explícita y que la norma regula"),
            ("autorización", "habilitación que una autoridad concede para prestar un servicio regulado, como corretaje de seguros o asesoría de inversión; el comercializador sin ella solo informa"),
        ],
        fundamentos=[
            "Un producto financiero tiene dos precios: el que se anuncia y el que se paga. El anunciado suele ser una tasa mensual baja, una comisión «de apertura» pequeña o una cuota atractiva. El pagado incluye los intereses sobre el saldo, los seguros que el producto exige, los cargos de mantención, las comisiones por uso y las penalidades que se activan si el cliente se atrasa o sale antes. La distancia entre ambos es el corazón de la comunicación clara: quien vende debe ser capaz de decir el segundo precio con la misma facilidad con que dice el primero. Medir esa distancia con un solo número comparable, la tasa equivalente anual, es el primer deber de la ficha.",
            "Los productos financieros se agrupan en nueve familias comerciales que conviene distinguir porque cada una concentra un riesgo de comunicación distinto. Cuentas y depósitos: el riesgo es la letra chica de mantención y los límites de garantía. Créditos: el riesgo es el costo total y el sobreendeudamiento. Tarjetas: el pago mínimo y el interés rotativo. Seguros: las exclusiones, carencias y deducibles. Servicios bancarios empresariales: la comisión por volumen y las condiciones de línea. Fondos e instrumentos: el riesgo de pérdida. Fintech: la custodia de los fondos y la regulación aplicable. Servicios de pago: los límites, las comisiones y la responsabilidad por operaciones no reconocidas. Soluciones de inversión: la promesa de rentabilidad.",
            "En cuentas y depósitos, lo que el cliente suele ignorar no es el producto sino su ecosistema: la cuenta corriente puede traer comisión de mantención, cobros por transferencias fuera de paquete, línea de crédito asociada con interés propio y un tope de operaciones gratuitas. Un depósito a plazo promete una tasa fija a cambio de inmovilizar el dinero, con una penalidad si se rescata antes y una garantía estatal que cubre hasta un monto y no es ilimitada. Decir «es seguro» sin precisar quién garantiza, hasta cuánto y bajo qué condición es una simplificación que puede inducir a error. Ariely mostró que «gratis» altera la decisión de forma desproporcionada: una cuenta «sin costo el primer año» atrae por el cero, aunque el segundo año traiga cargos. Thaler y Sunstein llaman sludge a la fricción deliberada, como un trámite de cierre que exige ir a una sucursal, que encarece salir de un producto. Los detalles regulatorios del sistema bancario pertenecen al programa de finanzas y banca.",
            "En créditos, la pregunta del cliente es «¿cuánto pago al mes?» y la que debería hacer es «¿cuánto pago en total y qué pasa si no puedo pagar?». La cuota es el atributo más fácil de comunicar y el menos informativo, porque alargar el plazo la reduce mientras eleva el costo total. Una comunicación clara incluye siempre capital, plazo, tasa, cargos y seguros, costo total y tasa equivalente anual, el efecto de un atraso y el derecho a prepagar con sus condiciones. Cuando el comercializador gana comisión por colocar, debe además decirlo, tema que la clase 11 y la clase 12 desarrollan.",
            "Las tarjetas combinan crédito rotativo y medio de pago, y su mayor trampa de comunicación es el pago mínimo. El cliente que paga solo el mínimo parece cumplir con el contrato, pero mantiene un saldo que genera interés sobre interés, de modo que una compra pequeña puede tardar años en cancelarse. Quien ofrece una tarjeta debe poder mostrar un ejemplo con cifras de cuánto tarda y cuánto cuesta pagar solo el mínimo, indicar las comisiones de mantención y de avance, y explicar el procedimiento ante un desconocimiento de operación. En Chile, la responsabilidad del titular ante fraudes con tarjetas la regula la {n:ley-20009}, cuya aplicación concreta se contrasta con el texto vigente.",
            "Los seguros son el producto donde la brecha entre expectativa y realidad es mayor, porque el cliente paga hoy por un evento que quizá no ocurra y descubre las condiciones solo al reclamar. Un seguro se comunica por cuatro atributos: qué cubre, qué excluye, cuánto debe pagar el asegurado antes de que opere la cobertura (deducible) y desde cuándo cubre (carencia). Una exclusión no comunicada es la causa más frecuente de reclamo y de pérdida de confianza. La intermediación de seguros está regulada: corredores y agentes tienen requisitos y deberes propios, que el régimen del {n:dfl-251} y la autoridad supervisora fijan, y que se estudian en el programa jurídico y en el de finanzas. Kahneman y Tversky describieron la aversión a la pérdida: el cliente pesa más una pérdida que una ganancia equivalente, lo que hace que un seguro se perciba mejor encuadrado como «evitar perder» que como «pagar una prima». Un buen vendedor no explota ese sesgo: lo declara y presenta el costo y la cobertura con el mismo encuadre.",
            "Los fondos e instrumentos de inversión introducen un atributo que las demás familias no tienen: el cliente puede perder parte o todo lo aportado. Eso obliga a que la comunicación distinga con nitidez lo que el producto promete de lo que el vendedor espera, y a que nunca se presente rentabilidad pasada como garantía de rentabilidad futura. La oferta de valores y la asesoría están sujetas a regulación del mercado de valores, tratada en la {n:ley-18045}, y el comercializador que no está autorizado para asesorar se limita a informar las características del producto, a recoger los datos que la norma exija y a derivar. Qué es riesgo, retorno o diversificación se estudia en el programa de finanzas, no aquí.",
            "Los productos fintech y los servicios de pago desplazan el riesgo hacia la tecnología y la custodia: si el cliente deja fondos en una plataforma, debe saber si esos fondos están separados del patrimonio de la empresa, quién la supervisa y qué ocurre si deja de operar. La {n:ley-21521}, de Fintec, regula varias de estas actividades y el esquema de finanzas abiertas, y su alcance se contrasta con el texto vigente. Un comercializador que representa una plataforma fintech debe evitar una confusión frecuente: que «innovadora» o «digital» suene a «autorizada» o «garantizada». La novedad no es una garantía y no puede usarse como argumento de seguridad.",
            "Los servicios bancarios empresariales (líneas de crédito, factoring, leasing, cuentas de recaudación, pagos masivos) se venden a personas que entienden de negocios pero no necesariamente del detalle contractual. Aun así, el deber de claridad no disminuye: una línea de capital de trabajo con comisión por no uso, un factoring con retención de porcentaje del documento o un leasing con valor residual y opción de compra son productos cuyo costo total solo se ve calculando. La comunicación con empresas es más técnica, pero los atributos son los mismos: costo total, plazo, garantías exigidas, covenants o condiciones de cumplimiento, causales de vencimiento anticipado y costo de salida.",
            "Una ficha de divulgación convierte estos deberes en un formato repetible. Debe ser breve, tener los mismos campos para todos los productos de la misma familia y estar escrita para ser leída por alguien que no es financiero. Sus campos mínimos son: producto y emisor, quién lo comercializa y si recibe comisión por ello, costo total, tasa equivalente anual, plazo, garantías o respaldo, exclusiones o riesgos principales, condiciones de salida y penalidades, qué hacer ante un reclamo y qué no está diciendo el vendedor porque no le corresponde (recomendar el producto como el más conveniente para esa persona). Los principios de protección del consumidor financiero de la OCDE piden precisamente esto: información clara, comparable y oportuna, trato justo y alineación de incentivos del proveedor. Una ficha completa no garantiza una venta honesta, pero hace imposible ocultar lo esencial sin dejar rastro.",
            "La línea entre técnica de venta y asesoría es el hilo conductor de esta clase. El comercializador puede explicar qué es el producto, cuánto cuesta, qué exige, qué riesgos tiene y cuáles son sus alternativas dentro de su oferta. No puede decir «esto es lo que usted debe hacer con su dinero» si no está autorizado para asesorar, ni presentar su preferencia comercial como si fuera una conclusión técnica sobre el interés del cliente. Esa frontera protege al cliente, y también protege al intermediario de responsabilidades que no tomó ni cobró. La clase 11 profundiza en cómo se conversa cerca de esa frontera sin cruzarla.",
        ],
        distinciones=[
            ("Informar no es asesorar", "informar describe el producto; asesorar recomienda qué producto conviene a una persona, y exige una autorización que el comercializador puede no tener"),
            ("Tasa anunciada no es costo total", "la tasa es un componente; el costo total incluye cargos, seguros, comisiones y penalidades"),
            ("Cuota baja no es crédito barato", "alargar el plazo baja la cuota y sube el costo total"),
            ("Depósito no es inversión de riesgo", "el primero tiene una garantía acotada; el segundo puede perder capital"),
            ("Rentabilidad pasada no es promesa", "el desempeño anterior no asegura el posterior y no puede presentarse como si lo hiciera"),
            ("Seguro contratado no es siniestro cubierto", "la cobertura depende de exclusiones, carencias y deducibles"),
            ("Innovación fintech no es autorización", "una plataforma puede ser nueva y no estar supervisada para la actividad que ofrece"),
            ("Comisión divulgada no es conflicto resuelto", "decir que se cobra una comisión informa, pero no elimina el incentivo a recomendar el producto que más paga"),
        ],
        metodo=[
            "identificar la familia del producto y la autorización que exige ofrecerlo, y confirmar que el comercializador la tiene o que su rol se limita a informar",
            "reunir los datos del contrato original: capital, plazo, tasa, cargos, seguros, garantías, exclusiones, condiciones de salida y penalidades",
            "calcular el costo total y la tasa equivalente anual, y contrastarlos con los que declara el emisor",
            "redactar la ficha de divulgación con los campos mínimos y con lenguaje comprensible para un no financiero",
            "preparar un ejemplo numérico del peor escenario razonable: atraso, pago mínimo, siniestro excluido o pérdida de valor",
            "declarar la comisión o remuneración que recibe el comercializador por colocar el producto",
            "verificar la comprensión pidiendo al cliente que explique con sus palabras costo, riesgo y salida",
            "registrar qué se informó, cuándo y con qué documento, y derivar lo que excede el rol",
        ],
        matriz_intro="La decisión comercial cambia según la familia de producto y la autorización disponible. La tabla indica qué debe hacerse y qué ocurre si falla.",
        matriz=[
            ("El cliente pregunta solo por la cuota de un crédito", "mostrar costo total y tasa equivalente anual junto a la cuota", "se dispone del contrato y del cálculo", "se oculta el costo real y se induce a contratar por la cuota"),
            ("El cliente pide una tarjeta y pagará el mínimo", "mostrar el ejemplo de pago mínimo con meses y costo", "se tiene un ejemplo numérico preparado", "el cliente se sobreendeuda sin entender cómo"),
            ("Un seguro se ofrece junto con un crédito", "informar que es separable o atado, su prima y sus exclusiones", "existe divulgación expresa de la condición", "venta atada no divulgada y reclamo posterior"),
            ("El cliente quiere saber si un fondo «es seguro»", "explicar el riesgo de pérdida y derivar la opinión de idoneidad", "hay material oficial del producto y un profesional autorizado al que derivar", "se emite una opinión sin autorización que puede ser asesoría encubierta"),
            ("Una fintech ofrece rentabilidad atractiva", "verificar autorización y custodia antes de comercializar", "el emisor presenta su registro y sus condiciones", "se promociona un servicio que no puede ofrecerse"),
            ("Una pyme pregunta por factoring", "mostrar costo total incluyendo retenciones y comisiones sobre documentos", "se simula con facturas reales del cliente", "el costo efectivo supera al de alternativas más simples"),
            ("El comercializador cobra comisión mayor por un producto", "declararla y ofrecer también el de menor comisión si calza con la necesidad", "la política interna exige comparar al menos dos opciones", "conflicto de interés no gestionado"),
            ("El cliente quiere contratar sin entender", "detener la venta y explicar de nuevo o derivar", "existe criterio escrito para rechazar una venta", "se vende un producto que el cliente no comprende"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina SpA es intermediaria sintética de un crédito de consumo que ofrece una institución financiera. Un cliente toma 3.000.000 de pesos a 12 cuotas mensuales iguales con tasa de 1,5 % mensual sobre saldo, un gasto de evaluación de 60.000 pesos que se descuenta al momento del desembolso y un seguro de desgravamen de 3.000 pesos mensuales que se suma a cada cuota. Se pide comunicar costo total y tasa equivalente anual (datos sintéticos, con fines pedagógicos).",
            pasos=[
                "Cuota sin seguro: C = P · i / (1 − (1 + i)^−n) con P = 3.000.000, i = 0,015 y n = 12. Resulta C ≈ 275.040 pesos.",
                "Cuota con seguro: 275.040 + 3.000 = 278.040 pesos mensuales.",
                "Total de pagos: 278.040 × 12 = 3.336.480 pesos. Al sumar el gasto de evaluación de 60.000, el cliente paga en total 3.396.480 pesos.",
                "Desembolso real: 3.000.000 − 60.000 = 2.940.000 pesos, porque el gasto se descuenta al inicio. El cliente recibe menos de lo que figura como capital.",
                "Costo en pesos: 3.396.480 − 2.940.000 = 456.480 pesos sobre un dinero efectivamente recibido de 2.940.000, es decir, 15,5 % en un año.",
                "Tasa mensual equivalente: se busca la tasa que iguala 2.940.000 con el valor presente de doce pagos de 278.040. Resulta aproximadamente 2,00 % mensual.",
                "Tasa anual equivalente: (1,02)^12 − 1 ≈ 26,9 %. La tasa anunciada de 1,5 % mensual, anualizada, equivale a 19,6 %; la diferencia de más de siete puntos la explican el gasto inicial y el seguro.",
                "Se redacta la ficha: «Usted recibe 2.940.000 pesos y devuelve 3.396.480 en 12 cuotas de 278.040. El costo anual equivalente es cercano a 27 %. Si se atrasa, se aplica interés por mora y puede afectar su historial de pago».",
            ],
            resultado="La comunicación honesta no dice «tasa de 1,5 %». Dice que la cuota es de 278.040 pesos, que el costo anual equivalente es cercano a 27 % y que el cliente recibe 2.940.000, no 3.000.000. Esa frase deja al cliente en condiciones de comparar con otra oferta. Los datos son sintéticos y el método oficial de cálculo de la carga anual equivalente se contrasta con la norma vigente.",
        ),
        ejemplo2=dict(
            enunciado="Una cliente sintética de Ruta Andina compra con tarjeta de crédito por 500.000 pesos y no hará más compras. El interés rotativo es de 3 % mensual y el pago mínimo es 5 % del saldo, con un piso de 10.000 pesos. ¿Cuánto tarda en terminar de pagar y cuánto paga en total si solo cubre el mínimo, y qué cambia si fija una cuota de 25.750 pesos?",
            pasos=[
                "Mes 1: el saldo crece a 500.000 × 1,03 = 515.000. El mínimo es 5 % de 515.000 = 25.750. Quedan 489.250.",
                "Mes 2: 489.250 × 1,03 = 503.927,5. El mínimo es 25.196. Quedan unos 478.731. El mínimo baja porque el saldo baja, y por eso la deuda se alarga.",
                "Al repetir el cálculo en una planilla, cuando el mínimo cae por debajo de 10.000 se aplica el piso. El saldo llega a cero tras 74 meses, más de seis años.",
                "Total pagado en esos 74 meses: unos 1.028.000 pesos. Intereses: unos 528.000 pesos sobre una compra de 500.000, y el total pagado, unos 1.028.000, es más del doble del precio de la compra.",
                "Alternativa: fijar la cuota inicial de 25.750 pesos sin reducirla. El saldo se cancela en 30 meses y se pagan unos 761.000 pesos en total. El interés baja a unos 261.000 pesos.",
                "Diferencia entre ambas conductas: unos 267.000 pesos de interés y 44 meses de deuda. La misma compra cuesta distinto según cómo se pague.",
            ],
            resultado="El pago mínimo es una forma de pagar cada vez menos al mes para deber más tiempo. Una comunicación clara obliga a mostrar este ejemplo con meses y pesos antes de entregar la tarjeta, en lugar de indicar solo la tasa mensual. Las cifras son sintéticas y se reproducen con la función del código de la clase.",
        ),
        codigo=dict(
            titulo="Costo total y tasa equivalente de un crédito de consumo",
            lenguaje="python",
            fuente='''def cuota(capital, i, n):
    return capital * i / (1 - (1 + i) ** -n)


def tasa_equivalente(desembolso, pagos):
    """Busca por bisección la tasa mensual que iguala desembolso y pagos."""
    bajo, alto = 0.0, 1.0
    for _ in range(200):
        medio = (bajo + alto) / 2
        valor = -desembolso + sum(p / (1 + medio) ** k for k, p in enumerate(pagos, 1))
        bajo, alto = (medio, alto) if valor > 0 else (bajo, medio)
    return medio


def ficha_credito(capital, i, n, gasto_inicial, seguro_mensual):
    c = round(cuota(capital, i, n))
    pagos = [c + seguro_mensual] * n
    desembolso = capital - gasto_inicial
    mensual = tasa_equivalente(desembolso, pagos)
    return {
        "cuota_sin_seguro": c,
        "cuota_con_seguro": c + seguro_mensual,
        "desembolso_real": desembolso,
        "costo_total": sum(pagos) + gasto_inicial,
        "tasa_mensual_equivalente": round(mensual * 100, 2),
        "tasa_anual_equivalente": round(((1 + mensual) ** 12 - 1) * 100, 1),
    }


def meses_pago_minimo(saldo, i, porcentaje, piso):
    meses, pagado = 0, 0.0
    while saldo > 0.5:
        saldo *= 1 + i
        pago = min(saldo, max(porcentaje * saldo, piso))
        saldo -= pago
        pagado += pago
        meses += 1
    return meses, round(pagado)


ficha = ficha_credito(3_000_000, 0.015, 12, 60_000, 3_000)
for clave, valor in ficha.items():
    print(clave, valor)
print("tarjeta, solo minimo:", meses_pago_minimo(500_000, 0.03, 0.05, 10_000))
''',
            explicacion="El código reproduce los dos ejemplos de la clase con datos sintéticos. La función `cuota` aplica la fórmula de cuota nivelada. La función `tasa_equivalente` no usa fórmula cerrada: busca por bisección la tasa mensual que hace que el valor presente de los pagos iguale al dinero efectivamente recibido, que es la idea detrás de cualquier medida de costo anual equivalente. La función `ficha_credito` ensambla los campos numéricos de la ficha de divulgación y `meses_pago_minimo` muestra cuánto tarda y cuánto cuesta pagar solo el mínimo. Al ejecutarlo debes ver una cuota con seguro de 278.040 pesos, un desembolso real de 2.940.000, un costo total de 3.396.480, una tasa mensual equivalente cercana a 2,0 %, una tasa anual equivalente cercana a 26,9 % y 74 meses para la tarjeta. Cambia el gasto inicial a cero y observa cuánto del costo extra se debía a ese cargo. El método oficial de la carga anual equivalente debe contrastarse con la norma vigente; este código ilustra el principio, no sustituye el cálculo normativo.",
        ),
        casos=[
            ("básico", "Un cliente de Ruta Andina pregunta únicamente cuánto pagará de cuota por un crédito de 1.500.000 pesos. El vendedor, apurado, responde con la cuota y no menciona seguro ni gasto de evaluación.", "La respuesta es verdadera pero incompleta: omite atributos que alteran el costo. La decisión correcta es entregar la ficha con costo total, tasa equivalente anual, seguro y gasto inicial antes de que el cliente firme, y registrar que se entregó. La completitud no es un adorno: es la condición para que la venta sea defendible."),
            ("intermedio", "El emisor paga a Ruta Andina una comisión mayor por colocar un seguro de vida asociado a un crédito. El cliente, que ya tiene un seguro propio, no sabe que el producto es separable.", "Hay una venta atada de hecho si no se divulga que el seguro es opcional. La decisión es informar que el seguro puede contratarse por separado y que existe una comisión por colocarlo, y ofrecer sin presión que el cliente use su seguro vigente si cumple las condiciones del emisor. Si el cliente igual quiere el seguro del emisor, se vende con la información completa."),
            ("avanzado", "Una fintech cliente de Ruta Andina propone comercializar a pequeños negocios una cuenta que «rinde 9 % sin riesgo». La empresa no puede mostrar a qué entidad supervisada están asociados los fondos ni cómo se invierten.", "La afirmación «sin riesgo» no puede sustentarse y sin autorización verificable la comercialización puede ser ilegal. La decisión es exigir primero el registro, la estructura de custodia y el texto del producto; mientras no existan, no se comercializa. Si existen, se comunica el riesgo real y se deja de usar «sin riesgo». El rechazo de la representación es una decisión legítima del intermediario."),
            ("experto", "Un banco ofrece a Ruta Andina una comisión escalonada que paga más a quien coloca más tarjetas, sin distinguir si el cliente puede pagarlas. La meta mensual solo puede alcanzarse ofreciendo tarjetas a clientes con poca capacidad de pago.", "El diseño del incentivo empuja a vender mal. La decisión es proponer que la comisión se condicione a pago puntual a 90 días, que se revierta si hay desconocimiento por falta de consentimiento y que se mida la calidad de la colocación. Si el banco no acepta, el intermediario evalúa no tomar la representación: un contrato cuyo cumplimiento exige perjudicar al cliente no es un buen negocio."),
        ],
        riesgos=[
            ("Jurídico", "Omitir costo total, cargos o seguros asociados, o presentar como segura una inversión que puede perder valor, puede constituir publicidad o información engañosa conforme a la {n:ley-19496}; ofrecer asesoría o intermediar valores y seguros sin la autorización que exigen la {n:ley-18045} o el {n:dfl-251} agrega responsabilidad regulatoria. El texto vigente manda sobre este material."),
            ("Ético", "Aprovechar que el cliente no entiende el producto para colocarlo, o usar su urgencia financiera como palanca de venta, contradice el deber de actuar en interés del cliente, aun si cada afirmación aislada es técnicamente cierta."),
            ("Comercial", "Una venta lograda con información incompleta se traduce en reclamos, reversión de comisiones, pérdida del contrato de representación y cartera de baja calidad, de modo que la ganancia inmediata se paga luego."),
            ("Reputacional", "Un solo caso de producto mal explicado, difundido en redes, desplaza la confianza de toda la cartera del intermediario y se asocia al emisor que representa."),
            ("Financiero", "El cliente puede sobreendeudarse, perder capital o pagar un seguro que no cubre lo que esperaba; el intermediario puede ver revertidas comisiones o asumir responsabilidad por la información entregada."),
        ],
        ejercicios=[
            "Calcula la cuota, el costo total y la tasa mensual equivalente de un crédito sintético de 2.000.000 de pesos a 18 cuotas con tasa de 1,4 % mensual, gasto inicial de 40.000 y seguro de 2.000 por mes, y redacta la frase de la ficha.",
            "Modifica el código para que reciba una comisión de prepago como porcentaje del saldo y muestra cómo cambia el costo si el cliente prepaga en el mes 6.",
            "Elabora una ficha de divulgación de un seguro de desgravamen ficticio con cobertura, exclusiones, deducible y carencia, y escribe tres preguntas para verificar que el cliente la entendió.",
            "Escribe dos frases que un vendedor de fondos podría decir sin ser asesoría, y dos que cruzarían la línea. Justifica cada una.",
            "Reproduce el ejemplo del pago mínimo con saldo de 300.000, tasa de 2,5 % y mínimo de 4 %. Explica cuánto más tarda respecto de una cuota fija equivalente a la primera cuota mínima.",
            "Identifica en una oferta real o sintética de cuenta digital cinco campos que la ficha debería exigir y que la publicidad omite.",
            "Redacta una política de una página para que Ruta Andina decida cuándo una representación fintech no puede aceptarse por falta de autorización o de información verificable.",
            "Simula una conversación de cinco turnos entre un cliente y un comercializador de factoring en la que el comercializador comunica el costo total sin recomendar si conviene o no.",
        ],
        errores=[
            ("Comunicar solo la cuota", "Entrega siempre costo total, tasa equivalente anual y qué ocurre si el cliente se atrasa."),
            ("Decir que algo es «seguro» sin precisar quién lo garantiza", "Explica la garantía con su monto, su alcance y sus condiciones, o no uses la palabra."),
            ("Confundir comisión divulgada con conflicto resuelto", "Divulga y además ofrece alternativas comparables cuando existan."),
            ("Ocultar el seguro atado en la letra del contrato", "Informa si es opcional o condición, su prima y su cobertura."),
            ("Presentar rentabilidad pasada como expectativa", "Indica explícitamente que el desempeño pasado no asegura el futuro y que el capital puede perder valor."),
            ("Usar lenguaje técnico para impresionar", "Reescribe cada condición en una frase que el cliente pueda repetir sin ayuda."),
            ("Dar por entendido sin verificar", "Pide al cliente que explique con sus palabras costo, riesgo y salida antes de continuar."),
            ("Aceptar representaciones sin revisar la autorización", "Exige registro, custodia y texto del producto antes de promocionar."),
        ],
        rubrica=[
            ("Completitud de la ficha", "30 %", "incluye costo total, tasa equivalente, plazo, garantías, exclusiones, salida y comisión del comercializador"),
            ("Exactitud numérica", "25 %", "las cifras coinciden con el contrato y el cálculo se reproduce desde los datos"),
            ("Comprensibilidad", "20 %", "un lector no financiero puede reexplicar costo, riesgo y salida"),
            ("Límite entre informar y asesorar", "25 %", "no emite recomendaciones personalizadas y declara cuándo deriva"),
        ],
        preguntas=[
            "¿Por qué la cuota es el atributo más fácil de comunicar y el menos informativo de un crédito?",
            "¿Qué diferencia hay entre tasa anunciada, costo total y tasa equivalente anual?",
            "¿Qué cuatro atributos debe comunicar quien ofrece un seguro y cuál suele causar más reclamos?",
            "¿Por qué el pago mínimo de una tarjeta puede duplicar el costo de una compra pequeña?",
            "¿Qué distingue informar sobre un fondo de asesorar sobre un fondo, y cuándo debe derivarse?",
            "¿Qué información debe exigirse antes de representar una fintech que promete rentabilidad?",
            "¿Qué campos mínimos debe tener una ficha de divulgación y por qué debe incluir la comisión del comercializador?",
        ],
        normas=["ley-19496", "dfl-251", "ley-21521", "ley-18045", "ley-20009"],
        refs=[("oecd-fcp", "principios-proteccion-consumidor-financiero"), ("thaler", "sludge"), ("ariely", "gratis"), ("kahneman", "aversion-perdida")],
        glosario=[
            ("costo total", "total cost of credit", "suma de todo lo que el cliente paga durante la vida de un crédito, incluidos cargos y seguros"),
            ("tasa equivalente anual", "annual percentage rate (APR)", "tasa anual que resume el costo financiero incluyendo cargos periódicos; en Chile se informa como carga anual equivalente"),
            ("deducible", "deductible", "monto que el asegurado paga antes de que opere la cobertura del seguro"),
            ("carencia", "waiting period", "periodo inicial durante el cual el seguro aún no cubre un evento"),
            ("exclusión", "exclusion", "evento o condición que el contrato deja fuera de la cobertura"),
            ("pago mínimo", "minimum payment", "monto mínimo exigido de una tarjeta de crédito, que deja saldo rotativo sujeto a interés"),
            ("venta atada", "tying", "condicionar la contratación de un producto a la de otro"),
            ("ficha de divulgación", "key facts statement", "documento breve y estandarizado con costo, riesgo, plazo y salida de un producto"),
            ("rentabilidad pasada", "past performance", "desempeño anterior de un instrumento, que no garantiza resultados futuros"),
            ("custodia", "custody", "resguardo de los fondos o valores del cliente por una entidad, separado o no del patrimonio de la plataforma"),
        ],
        programas_hermanos=[
            ("finance-and-banking-evolution-program", "teoría financiera: tasas, valor del dinero en el tiempo, riesgo y retorno, estructura del sistema bancario, productos y regulación prudencial"),
            ("integral-legal-studies-program", "régimen jurídico de contratos, consumo, seguros, valores y protección del consumidor financiero"),
            ("commerce-operating-system", "cómo operar la oferta de productos y los procesos de venta con indicadores y trazabilidad"),
        ],
    ),
    dict(
        n="11", slug="venta-consultiva-financiera-y-limites-con-la-asesoria",
        titulo="Venta consultiva financiera y límites con la asesoría autorizada",
        nivel="4 · Sectores y regulación", anfitriona="09.01", lab="07",
        pregunta="¿Cómo se conversa con un cliente para descubrir su necesidad real y ofrecerle un producto financiero sin cruzar hacia la asesoría que no se está autorizado a prestar, y cuándo la respuesta correcta es no vender?",
        tesis="La venta consultiva financiera descubre primero la situación, el objetivo y las restricciones del cliente y solo después presenta una opción de la oferta del comercializador. Lo que la distingue de la venta por impulso es que acepta un resultado incómodo: que la mejor decisión del cliente sea no contratar, contratar otra cosa o esperar. Lo que la distingue de la asesoría es la autorización: asesorar es recomendar a una persona concreta qué le conviene, con responsabilidad profesional y regulatoria sobre la recomendación, y el comercializador puede no tener ni lo uno ni lo otro. Esta clase enseña a hacer un buen descubrimiento, a aplicar el concepto de idoneidad como regla de decisión comercial, a registrar lo comunicado, a declarar comisiones y a rechazar una venta inadecuada. La teoría del riesgo, la planificación financiera y el marco jurídico se remiten a los programas hermanos.",
        resultados=["conducir un descubrimiento de necesidades financieras con preguntas abiertas, sin inducir la respuesta", "aplicar el concepto de idoneidad o adecuación como regla de decisión comercial documentada", "distinguir lo que un comercializador puede decir de lo que constituiría asesoría autorizada", "decidir entre vender, derivar y rechazar con criterios escritos y registrar la decisión", "divulgar comisiones e incentivos de modo que el cliente pueda ponderarlos"],
        def_simple="La venta consultiva financiera es preguntar antes de ofrecer, ofrecer solo lo que calza con lo que el cliente necesita y puede soportar, decir con claridad cuánto gana uno por la venta y negarse a vender cuando el producto no le sirve.",
        def_formal="La venta consultiva financiera es un proceso de comercialización orientado al cliente que comprende descubrimiento estructurado de situación, objetivo, horizonte, capacidad y tolerancia, verificación de la adecuación del producto a esos datos mediante criterios explícitos, divulgación de costos, riesgos y remuneración del comercializador, registro de lo comunicado y derivación cuando la consulta excede el rol autorizado. Se diferencia de la asesoría autorizada, que es la recomendación personalizada prestada por quien tiene habilitación y asume deberes fiduciarios o profesionales sobre ella.",
        conceptos=[
            ("descubrimiento", "fase de preguntas que levanta situación, objetivo, restricciones y experiencia del cliente antes de proponer nada"),
            ("idoneidad o adecuación", "juicio de que un producto es apropiado para el perfil, el objetivo y la capacidad de un cliente; en regímenes de asesoría autorizada es un deber legal, y aquí se usa como criterio comercial prudente"),
            ("asesoría autorizada", "recomendación personalizada de qué producto o estrategia conviene a un cliente, prestada por quien cuenta con la habilitación y asume la responsabilidad correspondiente"),
            ("comercializador", "quien presenta y vende productos de uno o más emisores y recibe remuneración por colocarlos; informa pero no sustituye al asesor"),
            ("derivación", "traspaso de la consulta a un profesional autorizado o al área especializada cuando excede el rol del comercializador"),
            ("capacidad de pago", "relación entre los ingresos del cliente y sus compromisos fijos; límite objetivo de cualquier crédito"),
            ("tolerancia a la pérdida", "grado de pérdida que el cliente puede soportar sin que cambien sus decisiones vitales"),
            ("conflicto de interés", "situación en que la remuneración o el interés del comercializador puede inclinarlo contra el mejor interés del cliente"),
            ("registro de venta", "evidencia escrita de lo preguntado, lo informado, la decisión del cliente y las razones de vender, derivar o rechazar"),
        ],
        fundamentos=[
            "El descubrimiento es la fase más valiosa y la más sacrificada. Rackham mostró, a partir del análisis de miles de visitas de venta, que las preguntas de situación, problema, implicación y necesidad de beneficio, que él llamó SPIN, predicen mejor el cierre en ventas complejas que cualquier técnica de presión. En finanzas el principio se endurece: no se trata solo de vender mejor sino de saber si hay algo que vender. Una pregunta de implicación como «¿qué ocurriría con sus pagos si su ingreso bajara 20 % durante tres meses?» no es una trampa de ventas: es la pregunta que descubre si el producto es soportable.",
            "El descubrimiento financiero cubre cinco dimensiones. La situación: ingresos, compromisos fijos, deudas, ahorros líquidos. El objetivo: para qué se necesita el producto y para cuándo. El horizonte: cuánto tiempo el cliente puede comprometer el dinero. La experiencia: si ha tenido productos parecidos y cómo le fue. La tolerancia: cuánto puede perder o pagar de más sin que su vida se desordene. Faltando cualquiera, la propuesta se hace a ciegas. Un descubrimiento completo no se parece a un interrogatorio, pero sí a un diagnóstico: cada pregunta existe para decidir algo, y quien pregunta debe poder decir qué decisión depende de la respuesta.",
            "La idoneidad o adecuación es el concepto que convierte el descubrimiento en decisión. Un producto es idóneo para un cliente cuando sus características son coherentes con el objetivo, el horizonte, la capacidad y la tolerancia declarados. En regímenes de asesoría de inversión autorizada, evaluar la idoneidad es un deber legal con requisitos propios que el programa jurídico y el de finanzas desarrollan. Un comercializador no autorizado a asesorar no emite ese juicio con autoridad profesional, pero sí aplica un criterio equivalente de prudencia comercial: no vende lo que sus propios datos muestran inadecuado. Esa regla tiene una virtud práctica: es escrita, aplicable y verificable por un tercero.",
            "Lo que distingue técnica de venta de asesoría no es el tono ni la profundidad de la conversación sino el contenido de la afirmación y la autorización de quien la hace. «Este crédito tiene cuota de 278.040 pesos y un costo anual equivalente cercano a 27 %» es información. «Este crédito le conviene más que el de su banco» es una comparación de conveniencia sobre un caso individual: asesoría, si se presenta como juicio técnico personalizado. «Con su ingreso, esta cuota representa más de 30 % y nuestra política no lo permite» es una aplicación de criterio comercial, no una recomendación sobre qué hacer con su dinero. La diferencia es sutil, y por eso se entrena con ejemplos.",
            "Sin autorización, el comercializador puede hacer cuatro cosas legítimas: describir productos, calcular costos con los datos del cliente, comparar dentro de su oferta con las mismas medidas y aplicar sus políticas de aceptación. No puede presentar su preferencia comercial como conclusión técnica, ni prometer rentabilidades, ni decirle a un cliente que deje su producto actual en razón de un análisis que no está habilitado a hacer, ni sugerir que una operación es segura. Cuando la consulta pasa de «¿cómo funciona?» a «¿qué me conviene hacer con mis ahorros?», el rol exige derivar: la derivación no es un fracaso comercial, es un acto de cumplimiento que protege al cliente y al comercializador.",
            "La derivación se diseña, no se improvisa. Una política de derivación tiene tres elementos: criterios que la activan (consultas de inversión personalizada, cambios de cobertura de seguros, situaciones de sobreendeudamiento, productos fuera de la oferta), destinatarios a quienes derivar (un asesor habilitado, el área de crédito, un abogado o un tercero independiente) y registro de que se derivó, con fecha y motivo. Sin esos tres elementos, la derivación se convierte en una frase ritual. Con ellos, es una herramienta de gestión de riesgo que, además, mejora la relación: el cliente percibe que el comercializador sabe dónde terminan sus competencias.",
            "El conflicto de interés es estructural en la intermediación: quien cobra por colocar tiene un incentivo a colocar. El problema no se resuelve negando el incentivo sino administrándolo. Fisher y Ury recomiendan separar a las personas del problema y centrarse en intereses, no en posiciones: aquí, el interés del cliente (resolver una necesidad al menor costo y riesgo razonables) y el interés del comercializador (cobrar) coinciden solo parcialmente. Se administra con tres prácticas: divulgar la remuneración, comparar al menos dos opciones razonables de la oferta cuando existan, y mantener criterios de rechazo que no dependan del nivel de comisión. La divulgación sola no basta, pero sin ella no hay base para el resto.",
            "La divulgación de comisiones tiene un diseño propio. Debe hacerse antes de la decisión, no en el contrato; debe ser comprensible, con montos o porcentajes y no solo con una cláusula genérica; y debe incluir cualquier incentivo adicional como bonos por volumen. «Recibo una comisión de 1,5 % del monto financiado por este crédito, pagada por el emisor» es una frase suficiente. «Podría percibir remuneraciones» no lo es. El propósito es que el cliente pueda ponderar el consejo que recibe a la luz del incentivo de quien lo da, que es una condición básica de una decisión libre. Los principios de protección del consumidor financiero de la OCDE incluyen la transparencia sobre remuneraciones y la alineación de incentivos.",
            "El registro de lo comunicado cumple tres funciones. Primero, demuestra que se informó lo necesario, lo que protege al comercializador ante un reclamo. Segundo, permite aprender: las ventas rechazadas y derivadas revelan dónde falla la captación. Tercero, disciplina la conversación, porque quien sabe que dejará constancia de lo que dijo tiende a decir lo que puede sostener. El registro mínimo incluye datos de descubrimiento, producto presentado, ficha entregada, comisión divulgada, decisión del cliente y decisión del comercializador con su motivo. Debe cumplir la normativa de datos personales: recoger solo lo necesario, informar su finalidad y proteger su acceso, con los alcances de la {n:ley-19628} y de la {n:ley-21719}.",
            "El rechazo de una venta es una competencia profesional, no una excepción. Se rechaza cuando el producto no es idóneo, cuando el cliente no comprende lo que contrata, cuando la capacidad de pago no alcanza o cuando la venta exigiría ocultar información. Rechazar se hace bien con tres elementos: una razón clara y no humillante, una alternativa cuando existe (otro producto, más información, volver más adelante) y registro. Thaler y Sunstein hablan de arquitectura de decisión: un proceso que hace fácil lo correcto y difícil lo incorrecto. Un sistema de ventas con criterios de rechazo y sin metas que castiguen rechazar es una arquitectura de decisión sana; uno que premia solo cerrar construye lo contrario.",
            "Todo lo anterior supone que el comercializador sabe lo que no sabe. Las metas de volumen sin control de calidad producen ventas inadecuadas, y la clase 12 muestra por qué. Pero hay una condición previa de esta clase: el comercializador forma su criterio con el programa de finanzas, que enseña tasas, riesgo y valoración, y con el jurídico, que enseña los deberes del régimen de consumo y de valores. La venta consultiva no es un atajo para vender sin saber finanzas; es la forma comercial de aplicar lo que se aprendió allí a una conversación con una persona.",
        ],
        distinciones=[
            ("Descubrir no es interrogar", "cada pregunta existe para decidir algo; si no hay decisión que dependa de la respuesta, sobra"),
            ("Idoneidad no es aprobación", "que un producto sea idóneo significa que no es incoherente con el perfil, no que sea el mejor posible"),
            ("Información no es recomendación", "informar describe y calcula; recomendar dice qué hacer con el dinero y puede ser asesoría"),
            ("Derivar no es abandonar", "derivar es entregar la consulta a quien puede responderla, con registro y seguimiento"),
            ("Divulgar no es neutralizar", "declarar la comisión informa al cliente, pero no obliga a que el comercializador deje de tenerla"),
            ("Rechazar no es perder", "una venta inadecuada cuesta más después que el ingreso que habría dado"),
            ("Persuadir no es presionar", "persuadir presenta razones verificables; presionar usa urgencia o culpa para acortar la reflexión"),
            ("Cliente informado no es cliente asesorado", "haber recibido datos no equivale a haber recibido una recomendación profesional personalizada"),
        ],
        metodo=[
            "abrir la conversación declarando el rol: quién es el comercializador, qué productos ofrece y que no presta asesoría salvo que esté autorizado",
            "levantar situación, objetivo, horizonte, experiencia y tolerancia con preguntas abiertas, y anotar las respuestas",
            "calcular capacidad de pago y comparar con los criterios escritos de la política de aceptación",
            "aplicar la regla de idoneidad: ¿es coherente el producto con el objetivo, el horizonte, la capacidad y la tolerancia?",
            "presentar la opción con ficha de divulgación, costo total, riesgos y restricciones, y comparar al menos dos alternativas de la oferta cuando existan",
            "declarar la comisión o incentivo y preguntar si el cliente desea continuar con esa información",
            "verificar comprensión pidiendo al cliente que explique con sus palabras costo, riesgo y salida",
            "decidir vender, derivar o rechazar con la regla escrita, y registrar la decisión con su motivo",
        ],
        matriz_intro="El proceso termina siempre en una de tres decisiones: vender, derivar o rechazar. La matriz muestra cuándo corresponde cada una y qué ocurre si el criterio falla.",
        matriz=[
            ("Producto coherente con objetivo y capacidad; el cliente comprende", "vender con ficha y comisión declarada", "criterios cumplidos y registro completo", "reclamo por información incompleta"),
            ("La cuota supera el umbral de la política de aceptación", "rechazar con razón clara y ofrecer alternativa menor o plazo diferente", "el umbral está escrito y se aplica a todos", "sobreendeudamiento y reversión de la venta"),
            ("El cliente pregunta qué hacer con sus ahorros", "derivar a asesor autorizado", "existe un destinatario habilitado y registro de la derivación", "asesoría no autorizada"),
            ("El cliente no comprende el costo ni el riesgo", "detener, explicar de nuevo con ejemplo y, si persiste, no vender", "hay criterio escrito de comprensión mínima", "venta de un producto no entendido"),
            ("Dos productos calzan y uno paga más comisión", "presentar ambos con la comisión de cada uno", "la política exige comparar y declarar", "conflicto de interés no gestionado"),
            ("El cliente tiene urgencia financiera", "evaluar con más cuidado y ofrecer información sobre alternativas", "se registra la urgencia como factor de riesgo, no de oportunidad", "se explota la vulnerabilidad del cliente"),
            ("Un producto de inversión con riesgo de pérdida para un cliente sin fondo de emergencia", "derivar o rechazar", "regla escrita sobre reserva mínima de liquidez", "pérdida que compromete la subsistencia del cliente"),
            ("El cliente pide que no se registre", "explicar que el registro protege a ambas partes y, si insiste, no avanzar", "política de registro obligatoria", "venta sin evidencia que se vuelve indefendible"),
        ],
        ejemplo=dict(
            enunciado="Una clienta sintética de Ruta Andina pide un crédito de consumo por el que pagaría una cuota de 150.000 pesos. Su ingreso mensual líquido es de 1.200.000 pesos y ya paga cuotas por 280.000 en otros compromisos. La política de aceptación (sintética, con fines didácticos) fija un máximo de 30 % de carga financiera sobre el ingreso. ¿Qué decisión corresponde y qué se le dice?",
            pasos=[
                "Carga actual: 280.000 / 1.200.000 = 23,3 %.",
                "Carga con la nueva cuota: (280.000 + 150.000) / 1.200.000 = 430.000 / 1.200.000 = 35,8 %.",
                "El umbral de la política es 30 %, es decir, 360.000 pesos de compromisos totales. El crédito pedido lo excede en 70.000 pesos.",
                "Margen disponible: 360.000 − 280.000 = 80.000 pesos de cuota máxima. Una cuota de 80.000 equivale a un crédito más pequeño o a un plazo más largo, con mayor costo total.",
                "La decisión no es «vender menos»: es rechazar la solicitud tal como está y presentar alternativas, sin recomendar cuál elegir. Se le informa que con esa cuota máxima podría solicitar un monto menor y se le entrega la ficha de cada opción.",
                "Se registra: datos de ingreso y cuotas, carga calculada, criterio aplicado, alternativas informadas y decisión de la clienta.",
            ],
            resultado="La venta original se rechaza con una razón numérica verificable, y la clienta recibe información sobre alternativas dentro de la capacidad. El comercializador no la asesoró sobre qué hacer con sus finanzas: aplicó una política escrita. Las cifras y el umbral son sintéticos; en una operación real, la política de acceso se contrasta con la regulación y con el emisor.",
        ),
        ejemplo2=dict(
            enunciado="Dos créditos sintéticos de 4.000.000 de pesos calzan con la misma necesidad de un cliente. El emisor X paga a Ruta Andina una comisión de 3 % del monto colocado y tiene un costo anual equivalente de 24 %. El emisor Y paga 1 % y tiene un costo anual equivalente de 21 %. ¿Qué debe hacerse con la divulgación y con la comparación?",
            pasos=[
                "Comisión por X: 3 % × 4.000.000 = 120.000 pesos. Comisión por Y: 1 % × 4.000.000 = 40.000 pesos. Diferencia de incentivo: 80.000 pesos a favor de X.",
                "Diferencia anual de costo para el cliente, tomando el costo anual equivalente como aproximación sobre un saldo de 4.000.000: (24 % − 21 %) × 4.000.000 = 120.000 pesos al año a favor de Y, en un año de plena utilización.",
                "El incentivo y el costo apuntan en direcciones opuestas: lo que más paga al comercializador es lo que más cuesta al cliente. Esa es la definición operativa de conflicto de interés.",
                "La práctica correcta es mostrar ambas fichas con el costo total, declarar las dos comisiones y no ocultar que Y es más barato para el cliente. No se afirma «Y le conviene más que X»; se dice que Y tiene un costo anual equivalente menor.",
                "Si el cliente elige X por una razón que no es el costo (por ejemplo, la sucursal cercana), se vende X con la divulgación hecha y se registra el motivo del cliente.",
                "Control interno: se mide qué proporción de las colocaciones va al producto de mayor comisión. Si supera con claridad la proporción de clientes para los que ese producto era el más barato, hay sesgo de incentivo que investigar.",
            ],
            resultado="El conflicto no se evita sino que se administra: el cliente conoce ambos costos y ambas comisiones, y la empresa mide si sus recomendaciones siguen al incentivo. La cifra de 80.000 pesos es el tamaño del incentivo; la de 120.000 es el tamaño del daño potencial. Ambas son sintéticas.",
        ),
        codigo=dict(
            titulo="Simulador de preguntas y regla de decisión: vender, derivar o rechazar",
            lenguaje="python",
            fuente='''UMBRAL_CARGA = 0.30
RESERVA_MINIMA_MESES = 3


def evaluar(cliente, producto):
    """Devuelve (decision, razones) con una regla escrita y reproducible."""
    razones = []
    if not cliente["comprende_costo_y_riesgo"]:
        return "rechazar", ["el cliente no logra explicar costo y riesgo con sus palabras"]
    if cliente["pide_recomendacion_personal"] and not producto["comercializador_autorizado"]:
        return "derivar", ["pide una recomendación personalizada y el comercializador no está autorizado"]
    if producto["tipo"] == "credito":
        carga = (cliente["cuotas_actuales"] + producto["cuota"]) / cliente["ingreso"]
        if carga > UMBRAL_CARGA:
            return "rechazar", [f"carga {carga:.1%} supera el umbral de {UMBRAL_CARGA:.0%}"]
        razones.append(f"carga {carga:.1%} dentro del umbral")
    if producto["tipo"] == "inversion":
        if cliente["fondo_emergencia_meses"] < RESERVA_MINIMA_MESES:
            return "derivar", ["fondo de emergencia menor al mínimo para productos con riesgo de pérdida"]
        if cliente["horizonte_meses"] < producto["horizonte_minimo_meses"]:
            return "rechazar", ["el horizonte del cliente es menor que el del producto"]
        razones.append("reserva y horizonte coherentes con el producto")
    return "vender", razones + ["ficha entregada y comisión declarada"]


clientes = [
    ("A", dict(ingreso=1_200_000, cuotas_actuales=280_000, comprende_costo_y_riesgo=True,
               pide_recomendacion_personal=False, fondo_emergencia_meses=1, horizonte_meses=12),
     dict(tipo="credito", cuota=150_000, comercializador_autorizado=False)),
    ("B", dict(ingreso=1_200_000, cuotas_actuales=200_000, comprende_costo_y_riesgo=True,
               pide_recomendacion_personal=False, fondo_emergencia_meses=1, horizonte_meses=12),
     dict(tipo="credito", cuota=100_000, comercializador_autorizado=False)),
    ("C", dict(ingreso=2_000_000, cuotas_actuales=0, comprende_costo_y_riesgo=True,
               pide_recomendacion_personal=False, fondo_emergencia_meses=1, horizonte_meses=24),
     dict(tipo="inversion", horizonte_minimo_meses=36, comercializador_autorizado=False)),
    ("D", dict(ingreso=2_000_000, cuotas_actuales=0, comprende_costo_y_riesgo=True,
               pide_recomendacion_personal=True, fondo_emergencia_meses=6, horizonte_meses=60),
     dict(tipo="inversion", horizonte_minimo_meses=36, comercializador_autorizado=False)),
]
for nombre, cliente, producto in clientes:
    print(nombre, *evaluar(cliente, producto))
''',
            explicacion="El código es un simulador mínimo de la regla de decisión de la clase. La función `evaluar` recibe los datos del descubrimiento y las características del producto, y aplica criterios en un orden deliberado: primero comprensión, luego autorización para asesorar, luego capacidad de pago en créditos y reserva y horizonte en inversiones. Devuelve una decisión (vender, derivar o rechazar) y sus razones, que es justamente lo que debe registrarse. La cliente A es la del ejemplo resuelto (carga de 35,8 %, rechazo). La cliente B tiene una carga de 25 % y se vende. El cliente C quiere una inversión con horizonte de 24 meses, pero la reserva de liquidez es menor que el mínimo, de modo que se deriva antes de evaluar horizonte. El cliente D pide una recomendación personalizada y el comercializador no está autorizado: se deriva. Observa que el orden de las reglas es una decisión de diseño: una regla de comprensión antes que todas evita vender algo que el cliente no entiende aunque calce en los números. Los umbrales son sintéticos y deben fijarse con la política del emisor, la regulación aplicable y el programa de finanzas.",
        ),
        casos=[
            ("básico", "Un cliente dice a Ruta Andina que quiere «lo más rentable» para sus 5.000.000 de pesos de ahorro, y pide que el comercializador le diga cuál fondo elegir.", "La consulta pasa de informar a asesorar. La decisión es explicar qué productos existen y sus riesgos, entregar las fichas y derivar la recomendación de cuál elegir a un asesor autorizado, dejando constancia. Decir «el fondo X es el mejor» sería una recomendación personalizada sin habilitación."),
            ("intermedio", "Un vendedor de Ruta Andina recibe un bono mensual si coloca diez créditos. Al día 28 va en ocho y tiene dos clientes con carga de 33 % y 36 % que podrían aprobarse si el ingreso declarado se redondeara hacia arriba.", "El bono empuja a violar la política y a falsear datos. La decisión es no alterar ningún dato, aplicar el umbral y rechazar ambas solicitudes con alternativas. Se reporta al responsable de cumplimiento que el diseño del bono crea presión a fin de mes. Falsear un ingreso es fraude y no una técnica de venta."),
            ("avanzado", "Una clienta adulta mayor con una pensión modesta pregunta por un depósito a plazo a cinco años que paga bien pero con penalidad de rescate de 4 %. Dice que quizá necesite el dinero para una operación.", "El horizonte del producto choca con la posible necesidad de liquidez. La decisión es informar con claridad la penalidad con un ejemplo en pesos, preguntar qué parte del dinero no necesitaría en el corto plazo, y aplicar la regla de reserva: si la liquidez puede ser necesaria, no se coloca el plazo largo. Si ella insiste, se registra el motivo y que se le informó. Cuidar la vulnerabilidad del cliente es parte de la regla."),
            ("experto", "Ruta Andina quiere lanzar un simulador web que «recomiende» el mejor producto a cada usuario usando sus respuestas. La gerencia propone llamarlo «asesor inteligente».", "Llamarlo asesor y emitir una recomendación personalizada puede constituir asesoría, con requisitos regulatorios. La decisión es rediseñarlo como herramienta de información y comparación: muestra costos y riesgos de cada producto con sus datos, aplica las reglas de aceptación y deriva a un asesor para recomendar. El nombre también importa: el nombre promete lo que el producto debe cumplir. Se consulta con el programa jurídico y con el emisor antes del lanzamiento."),
        ],
        riesgos=[
            ("Jurídico", "Prestar asesoría de inversión o de seguros sin la autorización exigida por la {n:ley-18045}, el {n:dfl-251} o la {n:ley-21521}, o presentar información incompleta que induzca a error en los términos de la {n:ley-19496}, expone a sanciones y a nulidad de lo vendido. El tratamiento de los datos del descubrimiento se rige por la {n:ley-19628} y la {n:ley-21719}."),
            ("Ético", "Usar el descubrimiento para identificar vulnerabilidades y explotarlas, en lugar de protegerlas, traiciona el sentido de la venta consultiva, aunque cada pregunta haya sido cortés."),
            ("Comercial", "Rechazar ventas inadecuadas reduce el volumen de corto plazo, pero un modelo que vende lo que el cliente no puede pagar produce morosidad, reversión de comisiones y pérdida del contrato de representación."),
            ("Reputacional", "Un solo caso de venta a un cliente vulnerable, difundido por medios, asocia la marca con abuso, con independencia de las demás ventas correctas."),
            ("Financiero", "La reversión de comisiones por ventas rechazadas posteriormente, los reclamos y el costo de remediación pueden superar la comisión original."),
        ],
        ejercicios=[
            "Escribe diez preguntas de descubrimiento para un crédito de consumo y señala qué decisión depende de cada respuesta. Elimina las que no sostienen ninguna decisión.",
            "Con la regla del código, evalúa cuatro clientes inventados y explica por qué cada decisión resulta la que sale.",
            "Modifica el código para añadir una regla de exposición máxima: no más de 10 % del patrimonio del cliente en productos con riesgo de pérdida. Prueba con tres casos.",
            "Clasifica diez frases de vendedores como información, criterio comercial o asesoría, y justifica cada clasificación.",
            "Redacta una frase de divulgación de comisión de 25 palabras para un seguro y otra para un crédito. Evalúa cuál es más clara.",
            "Diseña una política de derivación con criterios, destinatarios y registro, y pruébala con tres consultas ficticias.",
            "Escribe el diálogo de un rechazo responsable de una venta, con razón, alternativa y registro, de modo que el cliente no se sienta juzgado.",
            "Reescribe el nombre y la descripción de un simulador «asesor inteligente» para que no prometa asesoría que no presta.",
        ],
        errores=[
            ("Preguntar para vender y no para decidir", "Cada pregunta debe sostener una decisión; si no, es relleno o manipulación."),
            ("Presentar la preferencia comercial como criterio técnico", "Declara la comisión y compara con las mismas medidas."),
            ("Dar una recomendación personal sin autorización", "Deriva a un asesor habilitado y registra la derivación."),
            ("Rechazar sin razón ni alternativa", "Entrega una razón clara y, si existe, una alternativa dentro de la capacidad del cliente."),
            ("Redondear datos del cliente para que calce el umbral", "Nunca alteres datos: es fraude. Aplica el umbral o rechaza."),
            ("Dejar el registro para después", "Registra durante la conversación o inmediatamente después, mientras el contenido es exacto."),
            ("Tratar la urgencia del cliente como oportunidad", "La urgencia es un factor de riesgo y exige más cuidado, no menos."),
            ("Llamar «asesor» a una herramienta de ventas", "El nombre promete; usa términos que describan lo que realmente hace."),
        ],
        rubrica=[
            ("Calidad del descubrimiento", "25 %", "las preguntas cubren situación, objetivo, horizonte, experiencia y tolerancia, y cada una sostiene una decisión"),
            ("Aplicación de la regla de idoneidad", "30 %", "la decisión de vender, derivar o rechazar se deriva de criterios escritos y se reproduce"),
            ("Límite con la asesoría", "20 %", "no emite recomendaciones personalizadas y deriva cuando corresponde"),
            ("Divulgación y registro", "25 %", "declara comisión, entrega ficha y deja constancia completa"),
        ],
        preguntas=[
            "¿Qué distingue una pregunta de descubrimiento de una pregunta de manipulación?",
            "¿Por qué la idoneidad puede aplicarse como criterio comercial aun cuando el comercializador no está autorizado a asesorar?",
            "¿Qué tres cosas puede hacer legítimamente un comercializador sin autorización de asesoría y cuáles no?",
            "¿Qué elementos debe tener una política de derivación para ser algo más que una frase ritual?",
            "¿Por qué divulgar una comisión no neutraliza el conflicto de interés y qué prácticas lo administran?",
            "¿Cuándo corresponde rechazar una venta y cómo se hace sin humillar al cliente?",
            "¿Qué debe contener el registro de una venta y por qué beneficia a ambas partes?",
        ],
        normas=["ley-19496", "ley-18045", "dfl-251", "ley-21521", "ley-21719"],
        refs=[("rackham", "implicacion"), ("fisher-ury", "intereses"), ("thaler", "arquitectura-decision"), ("oecd-fcp", "principios-proteccion-consumidor-financiero")],
        glosario=[
            ("idoneidad", "suitability", "juicio de que un producto es apropiado para el perfil, objetivo y capacidad de un cliente"),
            ("descubrimiento", "discovery", "fase de preguntas que levanta la situación y necesidad del cliente antes de proponer"),
            ("asesoría autorizada", "authorized advice", "recomendación personalizada prestada por quien cuenta con habilitación y asume responsabilidad"),
            ("derivación", "referral to a specialist", "traspaso de la consulta a quien puede responderla"),
            ("capacidad de pago", "ability to pay", "relación entre ingresos y compromisos fijos del cliente"),
            ("tolerancia a la pérdida", "loss tolerance", "pérdida que el cliente puede soportar sin alterar decisiones vitales"),
            ("fondo de emergencia", "emergency fund", "reserva líquida que cubre gastos de varios meses"),
            ("conflicto de interés", "conflict of interest", "situación en que la remuneración del comercializador puede oponerse al interés del cliente"),
            ("política de aceptación", "acceptance policy", "criterios escritos de cuándo se vende, se deriva o se rechaza"),
            ("registro de venta", "sales record", "evidencia de lo comunicado, decidido y derivado"),
        ],
        programas_hermanos=[
            ("finance-and-banking-evolution-program", "fundamentos de riesgo, planificación financiera, tasas y evaluación de productos, que sostienen el criterio de idoneidad"),
            ("integral-legal-studies-program", "deberes de información, asesoría regulada, consentimiento y protección de datos del consumidor financiero"),
            ("executive-leadership-founder-program", "diseño de incentivos y cultura que permita rechazar ventas sin castigar al equipo"),
        ],
    ),
    dict(
        n="12", slug="etica-conflicto-de-interes-datos-posventa-y-reclamaciones",
        titulo="Ética, conflicto de interés, protección de datos, posventa y reclamaciones",
        nivel="5 · Criterio experto", anfitriona="23.12", lab="10",
        pregunta="¿Cómo se diseña una operación comercial de intermediación en la que vender bien sea más rentable que vender a cualquier costo, y qué se hace cuando el cliente reclama, pide sus datos o descubre que algo se le ocultó?",
        tesis="Las prácticas abusivas en ventas casi nunca nacen de personas malvadas: nacen de sistemas en que el incentivo premia el volumen, la supervisión mide solo cierres y el reclamo es un trámite que nadie quiere ver. Esta clase trata la ética de la intermediación como un problema de diseño: cómo se declaran y administran los conflictos de interés, cómo se recogen y protegen los datos personales, cómo se atiende al cliente después de la venta, cómo se tramitan los reclamos y cómo se construye una cultura donde rechazar una venta sea una decisión valorada. Incluye un caso real, Wells Fargo en 2016, para mostrar con hechos documentados qué ocurre cuando una meta de ventas cruzadas se convierte en la prioridad por encima del consentimiento del cliente. Todo lo jurídico se remite a integral-legal-studies-program y la teoría financiera a finance-and-banking-evolution-program; aquí se aprende a operar con criterio y evidencia.",
        resultados=["identificar y declarar conflictos de interés estructurales de un modelo de intermediación", "diseñar un esquema de remuneración con retención, reversión y medidas de calidad que no premie la venta engañosa", "aplicar principios de protección de datos personales al ciclo de vida de un lead y de un cliente", "estructurar un proceso de posventa y de reclamaciones con plazos, responsables e indicadores", "reconocer y rechazar prácticas de venta engañosa o presión indebida, y analizar un caso real de incentivos mal diseñados"],
        def_simple="La ética comercial operativa es el conjunto de reglas y hábitos que hacen que la empresa venda de modo que, si el cliente supiera todo lo que ella sabe, igual habría comprado, y que le responda de verdad cuando algo sale mal.",
        def_formal="La ética y el cumplimiento operativo de la intermediación comprenden los controles, procedimientos y prácticas que alinean los incentivos del intermediario con el interés del cliente y con la ley: identificación y administración de conflictos de interés, divulgación de remuneraciones, tratamiento lícito y proporcionado de datos personales, consentimiento verificable, atención posventa, tramitación de reclamos con plazos y trazabilidad, prevención de práctica engañosa o coercitiva y cultura de incentivos que valore el rechazo responsable de una venta inadecuada. Se evalúa por la existencia de controles, su operación efectiva y los resultados medibles.",
        conceptos=[
            ("conflicto de interés", "situación en la que el incentivo del intermediario puede inclinarlo a actuar contra el interés del cliente; existe aunque no se haya materializado el daño"),
            ("divulgación de comisión", "información oportuna y comprensible, antes de la decisión, de qué remuneración recibe el intermediario por la operación y de quién"),
            ("consentimiento verificable", "aceptación del cliente que puede acreditarse con evidencia y que se refiere a un producto concreto, no a una aceptación genérica"),
            ("dato personal", "información que identifica o hace identificable a una persona; su tratamiento exige base de licitud, finalidad, proporcionalidad y seguridad"),
            ("minimización", "principio de recoger solo los datos necesarios para la finalidad declarada y conservarlos solo mientras sea necesario"),
            ("reversión de comisión", "devolución o descuento de una comisión pagada cuando la venta se anula, se desconoce o se prueba inadecuada"),
            ("venta engañosa", "venta lograda con información falsa, incompleta o confusa que induce a error sobre las características, el precio o las condiciones"),
            ("presión indebida", "uso de urgencia, culpa, intimidación o repetición para acortar la reflexión del cliente y obtener una aceptación"),
            ("reclamación", "manifestación formal del cliente de disconformidad con un producto, servicio o práctica, que exige respuesta y trazabilidad"),
        ],
        fundamentos=[
            "El conflicto de interés es el rasgo estructural de cualquier intermediación remunerada. Jensen y Meckling formalizaron la relación de agencia: cuando una persona, el principal, delega una decisión en otra, el agente, y los intereses de ambos no coinciden por completo, aparecen costos de agencia que provienen de supervisar al agente, de obligarlo a comprometerse y de la pérdida residual que persiste igual. Un intermediario que cobra por colocar y un cliente que busca el mejor producto tienen intereses parcialmente alineados, nunca idénticos. Aceptar esto es el primer paso ético: no pretender que el incentivo no existe, sino diseñar un sistema que lo contenga.",
            "Eisenhardt, en su revisión de la teoría de agencia, mostró que el diseño del contrato determina qué se incentiva: un contrato basado en resultados, como la comisión por venta cerrada, traslada riesgo al agente y alinea su interés con el resultado, pero solo con el resultado que se mide. Si lo medido es el cierre, el agente optimiza el cierre; si lo medido incluye calidad de la venta, sus reclamos y su permanencia, el agente optimiza eso. La conclusión práctica es simple y exigente: toda variable que no se mide queda a merced del incentivo, y por eso los esquemas de comisión necesitan indicadores de calidad atados al pago.",
            "La divulgación de comisiones es una condición necesaria pero no suficiente. Su fundamento es sencillo: una persona que sabe cuánto gana su interlocutor por venderle algo puede ponderar mejor el consejo que recibe. La divulgación debe ser previa, concreta y comprensible, y debe incluir tanto la comisión de la operación como los bonos asociados. No debe confiarse en ella como sustituto de los demás controles, porque algunos clientes la leerán sin que cambie su decisión por falta de tiempo o de alternativas. Por eso se complementa con la regla de comparar al menos dos opciones y con criterios de rechazo independientes de la comisión, como se mostró en la clase 11.",
            "La presión indebida suele operar con técnicas cotidianas que, usadas con mala fe, obtienen aceptaciones que el cliente no daría reflexionando. Cialdini describió el principio de compromiso y coherencia: una persona que dice «sí» a algo pequeño tiende a ser coherente con ese sí en pedidos mayores, y quien dirige la conversación puede aprovecharlo para escalar paso a paso. Ese mismo principio, usado con transparencia, ayuda al cliente a avanzar en una decisión que él mismo quiere tomar. La frontera ética es la intención y la transparencia: si la técnica funciona porque el cliente no se da cuenta de que lo están dirigiendo, es manipulación; si funciona porque el cliente ve con claridad cada paso, es persuasión.",
            "La protección de datos personales organiza el ciclo de vida de lo que el intermediario sabe del cliente. En Chile, la {n:ley-19628} fue la norma histórica y la {n:ley-21719} moderniza el régimen, con principios como licitud, finalidad, proporcionalidad, calidad, seguridad y responsabilidad, derechos de acceso, rectificación, supresión y oposición, y una autoridad de control; su entrada en vigencia plena estaba programada para diciembre de 2026, de modo que debe contrastarse el estado vigente. Para un intermediario esto se traduce en reglas concretas: recoger solo los datos necesarios, informar su finalidad, no reutilizarlos para otra campaña sin base de licitud, protegerlos y borrarlos al terminar la necesidad. La teoría jurídica corresponde al programa legal.",
            "Un lead no es un regalo: es un dato personal tratado bajo ciertas condiciones. El intermediario que compra listas, que copia contactos de otras fuentes o que cruza datos de clientes con terceros para ofrecer productos financieros debe preguntarse con qué base lo hace y si el titular lo esperaría. La prueba práctica es sencilla: si el titular preguntara «¿cómo obtuvieron mis datos?», la empresa debe poder responder con una fuente, una finalidad y una base de licitud. Si la respuesta es «los compramos y no sabemos de dónde vienen», el riesgo jurídico y reputacional es evidente, y la corrección es suspender el uso hasta documentar el origen.",
            "La posventa no es una cortesía: es parte del producto. En intermediación, el cliente que contrata a través de un tercero sigue necesitando a alguien que responda cuando algo falla: una cuota mal cobrada, un siniestro rechazado, una comisión no informada. Una posventa seria tiene canales conocidos, plazos de respuesta, un responsable nombrado y trazabilidad, y distingue entre consultas, incidentes y reclamos. Medir el tiempo de primera respuesta, la tasa de resolución en el primer contacto y la proporción de clientes que vuelven a comprar después de un reclamo resuelto da una imagen más fiel de la calidad que cualquier encuesta de satisfacción puntual.",
            "El reclamo es el sistema inmunológico de la operación. La {n:ley-19496} establece los derechos del consumidor y da al Servicio Nacional del Consumidor (SERNAC) competencias en la materia, entre ellas recibir reclamos, mediar y fiscalizar; cada productor o proveedor debe, además, atender a sus clientes con arreglo a esa norma y a la regulación sectorial de su rubro. El detalle de plazos, mecanismos y sanciones se contrasta con el texto vigente. Operativamente, un reclamo se registra con fecha, se clasifica por causa, se responde en el plazo comprometido con una decisión fundada y se analiza en agregado para corregir la causa raíz. Thaler y Sunstein llaman sludge a los trámites que encarecen ejercer un derecho, y un proceso de reclamos con formularios opacos y respuestas dilatadas es sludge institucionalizado.",
            "Wells Fargo es el caso que demuestra cómo un sistema de incentivos puede producir conductas abusivas a gran escala. En septiembre de 2016 la Oficina de Protección Financiera del Consumidor de Estados Unidos (CFPB), la Oficina del Contralor de la Moneda (OCC) y la Fiscalía de la ciudad de Los Ángeles anunciaron acuerdos con el banco por prácticas de venta, en que empleados abrieron cuentas y solicitaron productos a nombre de clientes sin su autorización para cumplir metas de ventas cruzadas. Las multas combinadas fueron de 185 millones de dólares. La sección del caso real detalla los hechos y su lectura. La lección de diseño es que la meta, el sistema de medición y la presión jerárquica pesaron más que el consentimiento del cliente.",
            "La cultura de incentivos decide si los controles funcionan. Un control sin cultura es un trámite: el vendedor firma la ficha, pero la presión del cierre le muestra qué importa de verdad. Una cultura sana se reconoce por señales observables: se premia a quien rechaza una venta inadecuada, los errores se reportan sin represalia, el responsable de cumplimiento tiene acceso directo a la dirección, el bono no depende solo del volumen y las metas son alcanzables sin atajos. Se trata de la parte menos técnica y más determinante de la clase. La metodología para diseñar organizaciones y liderazgo se profundiza en executive-leadership-founder-program y modern-business-creation-program.",
            "El rechazo responsable de una venta es la contracara operativa de todo lo anterior. No es una negativa arbitraria, sino una decisión con criterio escrito, razón comunicada y registro: «no vendemos este producto a esta persona, por esta causa, y le ofrecemos esta alternativa». Rechazar bien exige que el sistema de incentivos no castigue al vendedor que rechaza y que el área de cumplimiento revise las razones para detectar si se usan de forma discriminatoria. El rechazo mejora la calidad de la cartera, reduce reclamos y es la prueba más clara de que la ética comercial no es un adorno sino una parte de la operación, con un costo y un beneficio medibles.",
        ],
        distinciones=[
            ("Declarar un conflicto no es resolverlo", "la declaración informa; la resolución exige reglas de comparación, criterios de rechazo e incentivos alineados"),
            ("Consentimiento no es firma", "un consentimiento verificable se refiere a un producto concreto y puede acreditarse con evidencia; una firma sin comprensión es solo un papel"),
            ("Dato útil no es dato lícito", "que un dato sea útil para vender no significa que haya base legítima para usarlo"),
            ("Reclamo no es amenaza", "es una señal de calidad que debe analizarse, no un costo que debe minimizarse"),
            ("Meta alta no es meta abusiva", "una meta es abusiva cuando solo puede alcanzarse eludiendo controles o el consentimiento"),
            ("Persuasión no es manipulación", "la primera presenta razones verificables; la segunda explota sesgos o urgencias sin que el cliente lo advierta"),
            ("Posventa no es retención", "la posventa atiende al cliente; la retención lo conserva, incluso cuando le conviene irse"),
            ("Cumplimiento no es ética", "cumplir la norma es el mínimo; la ética pregunta además si el cliente habría decidido igual con toda la información"),
        ],
        metodo=[
            "mapear los conflictos de interés estructurales: quién paga, quién cobra, qué se mide y qué conducta premia cada incentivo",
            "diseñar el esquema de remuneración con retención temporal, reversión por reclamo fundado e indicadores de calidad atados al pago",
            "definir la política de divulgación: qué se dice de la comisión, cuándo, en qué formato y con qué registro",
            "mapear el ciclo de vida de los datos personales: origen, finalidad, base de licitud, acceso, conservación y supresión",
            "establecer el proceso de consentimiento verificable para cada producto vendido y la evidencia que se conserva",
            "construir el flujo de posventa y reclamaciones con canales, plazos, responsables, clasificación por causa y análisis agregado",
            "fijar criterios de rechazo responsable y asegurar que el sistema de incentivos no castigue a quien rechaza",
            "medir, auditar y reportar a la dirección los indicadores de calidad, reclamo y cumplimiento, y corregir la causa raíz",
        ],
        matriz_intro="La matriz relaciona situaciones típicas de una operación de intermediación con la decisión ética y operativa que corresponde y con lo que ocurre si no se aplica.",
        matriz=[
            ("El esquema paga más por el producto de mayor margen para el emisor", "declarar la comisión, comparar dos opciones y atar el pago a indicadores de calidad", "existe política escrita y medición", "venta orientada por el incentivo"),
            ("Faltan cinco días para el cierre y el vendedor está bajo la meta", "no relajar ningún criterio; reportar el diseño de la meta si induce el atajo", "cumplimiento tiene acceso a la dirección", "falseo de datos o ventas sin consentimiento"),
            ("El cliente pide saber cómo se obtuvieron sus datos", "responder con fuente, finalidad y base de licitud, y atender sus derechos", "hay registro de origen del dato", "infracción de datos y daño reputacional"),
            ("Un lead proviene de una lista comprada sin trazabilidad", "suspender su uso hasta documentar el origen", "existe procedimiento de verificación", "uso ilícito de datos y reclamo"),
            ("Un cliente reclama que no autorizó un producto", "revisar la evidencia de consentimiento, revertir si no existe y analizar la causa", "hay evidencia verificable por venta", "reclamo fundado sin respuesta y reincidencia"),
            ("El vendedor presiona con una oferta que «vence hoy» sin que sea cierto", "retirar la práctica y sancionar si fue deliberada", "hay supervisión de guiones y llamadas", "práctica engañosa y presión indebida"),
            ("El tiempo de respuesta a reclamos supera el plazo comprometido", "escalar, corregir capacidad y notificar al cliente con fecha cierta", "existe indicador y responsable", "incumplimiento del plazo y pérdida de confianza"),
            ("Un vendedor rechaza una venta inadecuada y su bono baja", "corregir el diseño del bono para que no castigue el rechazo", "el sistema valora la calidad", "la cultura aprende que rechazar cuesta y deja de hacerlo"),
        ],
        ejemplo=dict(
            enunciado="Ruta Andina, como intermediaria sintética, gana una comisión de 20.000 pesos por cada producto financiero que coloca a nombre de un emisor. En un mes colocó 100 productos. En los 90 días siguientes, 8 de ellos son objeto de reclamo fundado por falta de consentimiento verificable. Se compara el esquema vigente (pago inmediato del 100 %) con uno rediseñado (pago inicial de 70 % y retención de 30 % por 90 días, con reversión total de la comisión si hay reclamo fundado).",
            pasos=[
                "Esquema vigente: comisión bruta = 100 × 20.000 = 2.000.000 pesos, pagada de inmediato.",
                "Reversión por 8 reclamos fundados: 8 × 20.000 = 160.000 pesos. El neto final es 2.000.000 − 160.000 = 1.840.000 pesos.",
                "Problema del esquema vigente: la empresa pagó 160.000 pesos que luego debe recuperar. Si el intermediario ya los gastó, el emisor asume el costo o descuenta de futuros pagos.",
                "Esquema rediseñado: pago inicial 70 % = 1.400.000 pesos. Retención 30 % = 600.000 pesos, que se libera a los 90 días.",
                "A los 90 días se revierten las comisiones de los 8 casos (160.000 pesos), que se descuentan de la retención: 600.000 − 160.000 = 440.000 liberados.",
                "Total recibido por el intermediario: 1.400.000 + 440.000 = 1.840.000 pesos. El resultado final es idéntico al del esquema vigente.",
                "Diferencia: en el esquema rediseñado no hay nada que recuperar, porque la reversión se cubre con la retención. El incentivo cambia: el cierre que luego se desconoce nunca se convirtió en dinero ya gastado.",
                "Indicador de calidad: tasa de reclamo fundado = 8 / 100 = 8 %. Se fija una meta de 2 % y un bono de calidad proporcional a la cercanía a esa meta.",
            ],
            resultado="El rediseño no cambia lo que gana el intermediario cuando vende bien; cambia cuándo lo cobra y quién asume el riesgo de la venta mal hecha. Con 8 % de reclamos fundados, el sistema detectó a tiempo que algo falla en el consentimiento, y la causa raíz es el siguiente paso. Todas las cifras son sintéticas.",
        ),
        ejemplo2=dict(
            enunciado="En el mismo periodo Ruta Andina tiene 500 contratos vigentes. Recibe 40 reclamos, resuelve 34 dentro del plazo comprometido, 12 resultan fundados y, de estos, 5 se deben a falta de consentimiento verificable. Además recibe 3 solicitudes de titulares de datos y las responde todas dentro del plazo. Se calculan indicadores y se decide qué corregir.",
            pasos=[
                "Tasa de reclamo: 40 / 500 = 8,0 % de los contratos vigentes, o 80 por cada mil.",
                "Cumplimiento de plazo: 34 / 40 = 85 %. El 15 % restante, 6 reclamos, se investiga por capacidad o por cuellos de botella.",
                "Proporción de reclamos fundados: 12 / 40 = 30 %. Los otros 28 pueden ser dudas o malentendidos que revelan información poco clara.",
                "Causa raíz principal: 5 / 12 = 41,7 % de los fundados se debe a falta de consentimiento verificable, que es la categoría más grave.",
                "Acción sobre la causa raíz: exigir confirmación del cliente por un canal independiente (mensaje con código o correo) antes de activar cada producto, y registrar la evidencia.",
                "Acción sobre el plazo: asignar un responsable a los reclamos pendientes y medir semanalmente la antigüedad; la meta es 95 % en plazo.",
                "Datos personales: 3 solicitudes respondidas en plazo; se registra el resultado y se revisa que el origen de cada dato esté documentado.",
            ],
            resultado="Los indicadores no se miran por separado: el 85 % de plazo cumplido es una señal operativa, el 41,7 % por falta de consentimiento es una señal ética, y ambas orientan acciones distintas. Un sistema que solo mide satisfacción o ventas no habría visto ninguna de las dos. Los datos son sintéticos.",
        ),
        codigo=dict(
            titulo="Pago de comisión con retención, reversión e indicadores de calidad",
            lenguaje="python",
            fuente='''def liquidar(ventas, comision, pct_inicial, reclamos_fundados):
    """Compara pago inmediato con pago con retención y reversión por reclamo fundado."""
    bruta = ventas * comision
    reversion = reclamos_fundados * comision
    inmediato_neto = bruta - reversion
    inicial = bruta * pct_inicial
    retenido = bruta - inicial
    liberado = retenido - reversion
    return {
        "bruta": bruta,
        "reversion": reversion,
        "neto_inmediato": inmediato_neto,
        "por_recuperar_si_inmediato": reversion,
        "pago_inicial_con_retencion": inicial,
        "retenido": retenido,
        "liberado_a_los_90_dias": liberado,
        "neto_con_retencion": inicial + liberado,
        "por_recuperar_con_retencion": max(0, -liberado),
        "tasa_reclamo_fundado": reclamos_fundados / ventas,
    }


def indicadores(vigentes, reclamos, en_plazo, fundados, sin_consentimiento):
    return {
        "tasa_reclamo": reclamos / vigentes,
        "cumplimiento_plazo": en_plazo / reclamos,
        "proporcion_fundados": fundados / reclamos,
        "causa_sin_consentimiento": sin_consentimiento / fundados,
    }


resultado = liquidar(100, 20_000, 0.70, 8)
for clave, valor in resultado.items():
    print(clave, round(valor, 3))
print()
for clave, valor in indicadores(500, 40, 34, 12, 5).items():
    print(clave, f"{valor:.1%}")
print("reversion mayor que retencion:", liquidar(100, 20_000, 0.70, 40)["por_recuperar_con_retencion"])
''',
            explicacion="El código reproduce el ejemplo resuelto y el segundo ejemplo con datos sintéticos. La función `liquidar` calcula, para un mismo volumen de ventas y de reclamos fundados, cuánto cobra el intermediario con pago inmediato y con retención, y cuánto queda por recuperar en cada esquema. Con 100 ventas, 20.000 pesos por venta y 8 reclamos fundados, ambos esquemas terminan en 1.840.000 pesos netos, pero con pago inmediato quedan 160.000 pesos por recuperar y con retención no queda nada. La función `indicadores` calcula las cuatro razones del segundo ejemplo: 8,0 % de tasa de reclamo, 85,0 % de cumplimiento de plazo, 30,0 % de reclamos fundados y 41,7 % de causa por falta de consentimiento. La última línea prueba un caso límite: si los reclamos fundados fueran 40 de 100, la reversión superaría la retención y quedarían 200.000 pesos por recuperar incluso con retención, de modo que la retención de 30 % protege solo hasta cierto nivel de calidad y debe calibrarse con datos reales. Cambia los parámetros y observa en qué punto el esquema deja de proteger.",
        ),
        caso_real=dict(
            titulo="Wells Fargo y las cuentas no autorizadas (2016)",
            hechos=[
                "En septiembre de 2016, la Oficina de Protección Financiera del Consumidor de Estados Unidos (CFPB), la Oficina del Contralor de la Moneda (OCC) y la Fiscalía de la ciudad de Los Ángeles anunciaron acuerdos con Wells Fargo & Company por prácticas de venta ilegales.",
                "Según las autoridades, empleados del banco abrieron cuentas de depósito y presentaron solicitudes de tarjetas de crédito a nombre de clientes sin su autorización, y movieron fondos entre cuentas existentes, para cumplir metas de ventas cruzadas.",
                "Las sanciones económicas combinadas fueron de 185 millones de dólares: 100 millones por la CFPB, 35 millones por la OCC y 50 millones por la fiscalía de Los Ángeles. Además hubo órdenes de reembolso a clientes afectados y de revisión de las prácticas de venta.",
                "El análisis citado en la orden de la CFPB identificó cerca de 1,5 millones de cuentas de depósito y unas 565.000 solicitudes de tarjetas de crédito que podían no haber sido autorizadas, según el análisis del propio banco.",
            ],
            fuente_clave="cfpb-wells-2016",
            lectura="El caso no prueba que el banco tuviera empleados particularmente deshonestos: muestra que una meta de ventas cruzadas, medida y presionada desde la jerarquía, convierte el consentimiento del cliente en un obstáculo y no en una condición. Es un ejemplo de lo que Jensen y Meckling llaman costo de agencia y de lo que Eisenhardt advierte sobre variables no medidas: cuando se mide el número de productos por cliente y no la existencia de consentimiento, el sistema premia lo medido. Para una operación de intermediación, la lección es de diseño: atar el pago a la calidad, exigir evidencia de consentimiento y proteger a quien rechaza. Para los detalles exactos de las órdenes, las cifras y su evolución posterior, consulta la fuente primaria; esta clase solo usa los hechos que sustenta.",
        ),
        casos=[
            ("básico", "Un vendedor de Ruta Andina descubre que la lista de contactos que le entregó un colega incluye correos de clientes de otra empresa. Le piden usarla para ofrecer tarjetas.", "Se desconoce el origen y la base de licitud de los datos. La decisión es no usar la lista, informar al responsable de cumplimiento y documentar su origen antes de cualquier contacto. Usarla expone a la empresa a infracción de datos y a un reclamo cuando el titular pregunte cómo obtuvieron su contacto."),
            ("intermedio", "A fin de mes, el supervisor propone «activar» productos para clientes que dijeron «lo voy a pensar», con la idea de que luego los confirmen. Así se cumple la meta del trimestre.", "Activar sin consentimiento es el patrón del caso Wells Fargo. La decisión es negarse, documentar la instrucción y escalarla. El cierre se hace con aceptación verificable o no se hace; la presión de la meta se plantea a la dirección como problema de diseño."),
            ("avanzado", "Un cliente reclama por un seguro que nunca recuerda haber contratado. Ruta Andina tiene una grabación en que el vendedor dice «es un beneficio de su tarjeta» sin mencionar la prima.", "La evidencia muestra información engañosa: el producto se presentó como beneficio y no como contrato oneroso. La decisión es revertir la venta, devolver las primas cobradas, informar al emisor, corregir el guion y revisar las demás ventas del vendedor. Se analiza si el incentivo contribuyó y se documenta la causa raíz. Negar el reclamo por la firma sería ignorar la comprensión."),
            ("experto", "El emisor principal de Ruta Andina ofrece un bono trimestral por superar 300 colocaciones, con la advertencia de que el bono se paga aunque haya reversiones posteriores. El sector tiene alta morosidad.", "El bono premia el volumen sin atarse a la calidad y traslada el riesgo al cliente. La decisión es negociar que se condicione a pago puntual a 90 días y a reversión por reclamo fundado, o rechazar el bono. Se prepara un plan de salida: si el emisor no acepta, la representación debe reevaluarse. Una cartera que depende de un incentivo mal diseñado es una deuda ética y financiera."),
        ],
        riesgos=[
            ("Jurídico", "La venta engañosa, la publicidad falsa o la información incompleta contravienen la {n:ley-19496} y pueden dar lugar a sanciones, indemnizaciones y reclamos colectivos; el tratamiento de datos personales sin base de licitud contraviene la {n:ley-19628} y, conforme a su entrada en vigencia, la {n:ley-21719}; y la responsabilidad ante operaciones con tarjetas no reconocidas se rige por la {n:ley-20009}. El texto vigente manda sobre este material."),
            ("Ético", "Diseñar incentivos que solo se cumplen eludiendo el consentimiento, o aprovechar la urgencia o la vulnerabilidad del cliente, es un fallo de integridad con independencia de que alguna norma lo sancione de modo específico."),
            ("Comercial", "Ventas sin consentimiento o con información incompleta generan reversiones, reclamos, pérdida de cartera y de la representación; el costo de remediar supera con frecuencia la comisión original."),
            ("Reputacional", "Un solo caso de práctica abusiva, amplificado por medios y redes, asocia a la marca con el abuso; el caso Wells Fargo muestra cómo una práctica se vuelve el rasgo definitorio de la reputación de una organización por años."),
            ("Financiero", "Reversiones masivas, multas, reembolsos a clientes y costos de rediseño del sistema pueden superar varias veces el ingreso generado por las ventas cuestionables."),
        ],
        ejercicios=[
            "Mapea los conflictos de interés de un modelo de intermediación de seguros: quién paga, quién cobra, qué se mide y qué conducta premia cada incentivo.",
            "Rediseña un esquema de comisión sin retención para que incluya retención de 25 % a 60 días, reversión por reclamo fundado y un bono de calidad, y compara con el original usando el código.",
            "Modifica el código para que la retención sea progresiva según la tasa de reclamo del vendedor y prueba con tres perfiles.",
            "Escribe una política de una página sobre el uso de leads: origen, finalidad, base de licitud, conservación y supresión.",
            "Clasifica quince frases de ventas como persuasión legítima, presión indebida o información engañosa, y justifica cada una.",
            "Diseña un proceso de reclamos con canales, plazos, responsables y un tablero con cinco indicadores, y explica qué decisión permite cada uno.",
            "Analiza el caso Wells Fargo con tus propias palabras: qué se medía, qué se premiaba y qué se omitió, y qué control habría detectado el patrón antes.",
            "Redacta el guion de un rechazo responsable de una venta con razón, alternativa y registro, y evalúa si el vendedor queda penalizado por el diseño del bono.",
        ],
        errores=[
            ("Creer que declarar la comisión resuelve el conflicto", "La declaración es el punto de partida: añade comparación, criterios de rechazo y pago atado a calidad."),
            ("Pagar comisiones inmediatas sin retención ni reversión", "Ata el cobro a la calidad: retención temporal y reversión por reclamo fundado."),
            ("Tratar los leads como un activo sin origen", "Documenta fuente, finalidad y base de licitud; sin ellas no se usa."),
            ("Considerar el reclamo como un costo que reducir", "Analiza el reclamo como señal de calidad y corrige la causa raíz."),
            ("Fijar metas que solo se alcanzan con atajos", "Revisa que la meta sea alcanzable cumpliendo todos los controles."),
            ("Dar por válido un consentimiento genérico", "Exige aceptación específica por producto, con evidencia verificable."),
            ("Medir solo cierres y satisfacción puntual", "Incluye reclamos, reversiones, permanencia y consentimiento verificable."),
            ("Sancionar al vendedor que rechaza una venta", "Valora el rechazo responsable en el sistema de evaluación y bonos."),
        ],
        rubrica=[
            ("Identificación de conflictos y diseño de incentivos", "30 %", "mapea quién paga, cobra y mide, y diseña retención, reversión y calidad atadas al pago"),
            ("Datos personales y consentimiento", "20 %", "documenta origen, finalidad, base de licitud y evidencia de consentimiento por producto"),
            ("Posventa y reclamos", "25 %", "define canales, plazos, responsables, clasificación por causa e indicadores con acciones"),
            ("Análisis del caso y rechazo responsable", "25 %", "usa solo hechos sustentados del caso real y propone controles y criterio de rechazo concretos"),
        ],
        preguntas=[
            "¿Por qué el conflicto de interés es estructural en la intermediación y qué significa administrarlo en lugar de negarlo?",
            "¿Qué variables no medidas quedan a merced del incentivo y cómo se atan a la remuneración?",
            "¿Qué debe poder responder una empresa cuando un titular pregunta cómo obtuvo sus datos?",
            "¿Qué diferencia hay entre consulta, incidente y reclamo, y qué debe registrarse de cada uno?",
            "¿Qué hechos del caso Wells Fargo sustenta la fuente y cuál es la lección de diseño?",
            "¿Cómo se distingue persuasión legítima de presión indebida o manipulación?",
            "¿Por qué la retención temporal de comisiones protege hasta cierto nivel de reclamos y no más?",
        ],
        normas=["ley-19496", "ley-19628", "ley-21719", "ley-20009", "ley-20393"],
        refs=[("cfpb-wells-2016", "incentivos-y-cuentas-no-autorizadas"), ("jensen-meckling", "costos-de-agencia"), ("eisenhardt-agency", "contrato-comportamiento-resultado"), ("cialdini", "compromiso"), ("thaler", "sludge")],
        glosario=[
            ("conflicto de interés", "conflict of interest", "situación en que el incentivo del intermediario puede oponerse al interés del cliente"),
            ("costo de agencia", "agency cost", "costo de supervisar, comprometer y tolerar la divergencia entre principal y agente"),
            ("consentimiento verificable", "verifiable consent", "aceptación específica del cliente que puede acreditarse con evidencia"),
            ("minimización de datos", "data minimization", "recoger y conservar solo los datos necesarios para la finalidad declarada"),
            ("base de licitud", "lawful basis", "fundamento jurídico que legitima el tratamiento de datos personales"),
            ("reversión de comisión", "clawback", "devolución o descuento de una comisión cuando la venta se anula o prueba inadecuada"),
            ("retención", "holdback", "porción de la comisión que se paga solo tras un periodo de verificación"),
            ("venta cruzada", "cross-selling", "oferta de productos adicionales a un cliente existente"),
            ("reclamación", "complaint", "manifestación formal de disconformidad que exige respuesta y trazabilidad"),
            ("fricción deliberada", "sludge", "trámite que encarece ejercer un derecho o salir de un producto"),
        ],
        programas_hermanos=[
            ("integral-legal-studies-program", "régimen de protección del consumidor, datos personales, responsabilidad y reclamos"),
            ("finance-and-banking-evolution-program", "teoría financiera y prácticas del sistema bancario referidas a productos y consumidor financiero"),
            ("executive-leadership-founder-program", "cultura, liderazgo e incentivos que sostienen controles"),
            ("modern-business-creation-program", "diseño de modelos de negocio y operación responsable"),
            ("state-of-knowledge-observatory", "seguimiento del estado vigente de normas y evidencia sobre prácticas de venta"),
        ],
    ),
]
