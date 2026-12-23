# Laboratorio 08 — Proyecto de representación comercial internacional

[⬅ Anterior](lab-07-simulador-de-venta-consultiva-financiera.md) · [Especialización](../README.md) · [Siguiente ➡](lab-09-caso-de-intermediacion-tecnologica.md)

## 🎯 Objetivo

Diseñar el plan de representación en Chile de un proveedor extranjero ficticio: costo de internación, precio, comisión, exclusividad territorial, reparto de riesgos y términos mínimos del contrato.

## 📌 Contexto

Representar a un proveedor extranjero parece sólo vender más; en realidad exige calcular qué cuesta traer el producto, quién responde por el riesgo en cada tramo y qué se pacta sobre exclusividad. Las cifras aduaneras cambian por tratado y por producto, así que el ejercicio usa supuestos marcados y obliga a identificar qué fuente oficial los confirma.

## 🧰 Insumos

- La [plantilla del plan de representación internacional](../../../../templates/intermediation/plan-representacion-internacional.md) y la [lista de verificación del contrato de agencia](../../../../templates/intermediation/contrato-agencia-checklist.md).
- El módulo [internacional.py](../../../../simulations/intermediacion/internacional.py) que calcula el costo en destino y el margen.
- Los datos del proveedor «Valle Sagrado Packaging S.A.C.», ficticio, y de tres cotizaciones de flete y seguro (ver «Datos de práctica»).

## 🪜 Procedimiento

1. Describe al proveedor, el producto, el mercado chileno objetivo y la ventaja que justifica una representación
2. Calcula el costo en destino de un embarque con valor FOB, flete, seguro, arancel y tipo de cambio supuestos, indicando qué datos hay que verificar en fuentes oficiales
3. Calcula la comisión del representante y el precio de venta que resulta con el margen del importador
4. Elige el Incoterm que reparte el riesgo y explica quién responde en cada tramo
5. Define territorio, exclusividad, metas mínimas y consecuencia de no cumplirlas
6. Identifica los riesgos regulatorios, de cumplimiento y de pago, y las preguntas que se enviarían a un abogado o agente de aduanas
7. Redacta el plan de una página y la lista de las diez preguntas de debida diligencia al proveedor

## 🗂️ Datos de práctica

Proveedor ficticio: Valle Sagrado Packaging S.A.C. (Perú). Embarque de 5.000 unidades a USD 10 FOB. Flete: USD 4.000. Seguro: 0,5 % sobre el valor FOB más flete. Arancel hipotético: 6 % sobre CIF (dato ficticio que debe verificarse con el arancel vigente y el tratado aplicable). Tipo de cambio supuesto: 950 pesos por dólar. Comisión del representante: 6 % sobre FOB. Términos en discusión: exclusividad territorial para Chile por 24 meses, meta mínima de compra de 40.000 unidades al año y término con aviso de 90 días.

## 📥 Entregable

Plan de representación con costo en destino calculado, Incoterm elegido, términos de exclusividad y lista de debida diligencia.

## 📏 Criterios de calidad

- Cada dato aduanero se marca como supuesto a verificar y se indica la fuente oficial que lo confirma.
- El Incoterm elegido corresponde al control real que el comprador tiene sobre el transporte.
- La exclusividad se acompaña de una meta mínima y un mecanismo de pérdida si no se alcanza.
- La lista de debida diligencia incluye origen legal del producto, cumplimiento y capacidad de entrega.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Cada dato aduanero se marca como supuesto a verificar y se indica la fuente oficial que lo confirma | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| El Incoterm elegido corresponde al control real que el comprador tiene sobre el transporte | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La exclusividad se acompaña de una meta mínima y un mecanismo de pérdida si no se alcanza | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La lista de debida diligencia incluye origen legal del producto, cumplimiento y capacidad de entrega | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Con 5.000 unidades a USD 10 FOB, el valor FOB es USD 50.000; con flete de 4.000 y seguro de 0,5 % sobre 54.000 (270), el valor CIF es 54.270. Con un arancel hipotético de 6 % sobre CIF (3.256,2), la base internada sin IVA es 57.526,2, es decir 11,505 por unidad; a 950 pesos por dólar son 54.649.890 de costo en destino sin IVA. La comisión del representante de 6 % sobre FOB es USD 3.000, y el precio de venta debe cubrirla. El arancel y los requisitos son supuestos: deben contrastarse con el arancel vigente y el tratado aplicable. Un Incoterm FOB deja al comprador el riesgo desde el embarque, por lo que exige contratar seguro; un DAP lo traslada al vendedor hasta destino y suele convenir cuando el comprador carece de experiencia en logística. La exclusividad territorial para Chile se pacta con una meta mínima de compra y una cláusula que la convierte en no exclusiva si no se alcanza; se consulta al programa jurídico y a un agente de aduanas.

## ⚠️ Errores habituales

- Usar un arancel sin verificarlo con la fuente oficial.
- Pactar exclusividad sin una meta mínima ni consecuencia por incumplirla.
- Elegir un Incoterm sin considerar quién controla el transporte.
- Omitir la debida diligencia sobre el origen y el cumplimiento del proveedor.

## ➕ Extensión

Extensión: compara FOB con DAP para el mismo embarque, estima quién asume cada tramo de riesgo y decide qué Incoterm conviene a un importador sin experiencia logística.

## 🔗 Clases que lo sostienen

[Clase 09](../clase-09-comercio-internacional-y-representacion-de-proveedores-extranjeros.md).
