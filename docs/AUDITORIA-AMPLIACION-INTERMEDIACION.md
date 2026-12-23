# Auditoría y ampliación: intermediación comercial, representación, distribución y venta especializada

> Informe de la ampliación de intermediación comercial (sin publicar, sobre la versión 1.6.0). Complementa la
> [auditoría de ampliación integral](AUDITORIA-AMPLIACION-INTEGRAL.md) y la
> [de reputación](AUDITORIA-AMPLIACION-REPUTACION.md). La especialización resultante es
> [Intermediación comercial, representación, distribución y venta especializada](../curriculum/specializations/intermediacion-comercial-y-venta-especializada/README.md).

## 1. Qué se revisó

README, currículo (24 partes, 336 clases), rutas por rol, laboratorios, casos, glosario, registro de fuentes,
evaluaciones y validadores. Se leyeron con detalle las partes 08 (fundamentos de ventas), 09 (venta consultiva), 10
(negociación), 11 (prospección), 15 (e-commerce y marketplaces), 16 (CRM y sales operations), 17 (RevOps), 22
(go-to-market y canales), 23 (dirección comercial) y 24 (regulación y capstone).

La arquitectura se conservó: **24 partes × 14 clases = 336 clases**, identificadores, licencias, contadores y caso
persistente (Ruta Andina SpA). El Markdown se genera desde `curriculum/spec/`; esta ampliación sigue ese mismo
procedimiento.

## 2. Diagnóstico antes de la ampliación

Menciones medidas sobre `curriculum/part-*` antes del cambio (archivos con al menos una mención):

| Término | Archivos | Lectura |
|---|---|---|
| agente comercial, representante comercial, comisionista | 0 | no existía |
| corredor, corretaje, consignación, licenciamiento, mayorista | 0 | no existía |
| retainer, success fee, clawback | 0 | no existía |
| Incoterms, comercio internacional, importación | 0 | no existía |
| producto financiero, bancari-, tarjeta de crédito, suitability | 0 | no existía |
| distribuidor, franquicia | 1 | mención aislada |
| mandato, exclusividad | 6 y 3 | sólo en contextos de cuenta o de contrato B2B |
| comisión, comisiones | 18 y 11 | casi siempre como compensación de vendedores internos |
| afiliados, referidos, marketplace | 4, 17 y 17 | como tácticas de adquisición, no como modelos de intermediación |
| partnership, canal indirecto, key account | 14, 4 y 14 | como canal de crecimiento, sin contrato ni economía |

## 3. Cobertura por tema pedido

Clasificación: **EXISTENTE** (se cubre con profundidad), **PARCIAL** (se cubre sin el ángulo de intermediación) y
**FALTANTE**. Se amplió la clase existente antes de crear contenido nuevo.

| Tema | Antes | Dónde estaba | Qué se hizo |
|---|---|---|---|
| Fundamentos de ventas, prospección y venta consultiva | EXISTENTE | partes 08, 09 y 11 | se reutilizan; la clase 11 los aplica a productos financieros |
| Negociación | EXISTENTE | parte 10 | ampliación W en 10.09 (agencia, comisión, exclusividad, terminación) |
| Canales directos e indirectos | PARCIAL | 22.07 y 22.08 | ampliación X; clases 03 y 04 de la especialización |
| Gestión de socios y alianzas | PARCIAL | 22.06 | clase 05 y rol `alianzas-y-partnerships` |
| CRM y pipeline | EXISTENTE | parte 16 | ampliación AB en 16.07; clase 08 y laboratorio 04 |
| Compensaciones | PARCIAL | 23.05 | ampliación Z; clases 06 y 07, laboratorios 02 y 03 con código |
| Dirección comercial | EXISTENTE | parte 23 | ampliación V en 23.02 |
| Ética y regulación | PARCIAL | 24.12 | ampliación AC; clases 10, 11 y 12 |
| Profesiones de intermediación | FALTANTE | — | clase 01 (20 profesiones) y 5 roles nuevos |
| Representación, agencia, mandato y comisión mercantil | FALTANTE | — | clases 02 y 03 |
| Distribución, consignación, franquicia, licenciamiento | FALTANTE | — | clase 04 |
| Referidos, afiliación, marketplaces e intermediación tecnológica | PARCIAL | 15.11 | ampliación Y; clase 05 |
| Modelos de remuneración con ejercicios | FALTANTE | — | clases 06 y 07 y el simulador de comisiones |
| Comercio internacional y representación extranjera | FALTANTE | — | ampliación AA en 22.12; clase 09 |
| Productos financieros y bancarios | FALTANTE | — | clases 10 y 11 y laboratorios 06 y 07 |

## 4. Qué se agregó

- **Especialización transversal** con 12 clases de entre 5.034 y 6.459 palabras (67.640 en total), 10 laboratorios,
  8 casos de decisión (6 sintéticos y 2 reales verificados), evaluación integradora, 16 rutas por profesión y 5
  niveles de dominio. Cada clase incluye definición simple y formal, dos ejemplos resueltos con cifras, código
  Python ejecutable, glosario bilingüe, riesgos jurídicos, éticos, comerciales y reputacionales, evaluación con
  rúbrica y referencias ancladas a una idea concreta.
- **Ocho ampliaciones** (ejes V–AC) en 23.02, 10.09, 22.07, 15.11, 23.05, 22.12, 16.07 y 24.12.
- **Cinco roles nuevos** (de 17 a 22): agente comercial independiente, distribuidor y mayorista, comercio
  internacional, productos financieros y bancarios, y alianzas y partnerships; más variantes para Account
  Executive, Key Account Manager, Business Development Manager y consultor comercial.
- **Simuladores reproducibles** en `simulations/intermediacion/` (comisiones, rentabilidad, CRM, proveedores, venta
  financiera e internacional) con 41 pruebas verificadas a mano, y diez plantillas en `templates/intermediation/`.
- **Fuentes**: nueve obras y cinco normas chilenas, verificadas con DOI, ISBN o URL oficial (sección 6).

## 5. Integración con los programas hermanos

La teoría financiera, jurídica y empresarial no se reproduce: se remite a los siete programas hermanos con límites
explícitos en [Integración con los programas hermanos](INTEGRACION-PROGRAMAS-HERMANOS.md).

## 6. Verificación de fuentes y límites

- Las referencias bibliográficas se registraron con DOI (Crossref) o ISBN-13 (Open Library). Eur-Lex y OECD bloquean
  a clientes automatizados: la Directiva 86/653/CEE se contrastó en una copia oficial del Reino Unido y los
  Principios de la OCDE en una copia del PDF; ambas notas figuran en el registro.
- **Wells Fargo (CFPB, 2016).** Se verificaron en la página oficial de la CFPB la multa de 100 millones de dólares, las
  sanciones adicionales de 35 millones (OCC) y 50 millones (Ciudad y Condado de Los Ángeles), el orden de magnitud de
  cuentas y solicitudes posiblemente no autorizadas según el análisis del banco y los reembolsos esperados de al
  menos 2,5 millones. La suma de 185 millones es un cálculo propio. Se retiraron dos datos de memoria que la fuente
  no contiene (despidos y su periodo).
- **La Polar (2011).** Los hechos provienen de comunicados del Sernac y de la CMF (ex SVS). Se descartaron dos
  cifras que sólo constaban en prensa.
- **Caso Ingmar contra Eaton Leonard (TJUE).** No se pudo verificar la sentencia desde fuente primaria; se
  retiró de la clase 03 en lugar de citarla de memoria.
- Los rangos de comisión, margen y salario de los ejercicios y de las rutas son didácticos u orientativos.
- Las normas se enseñan como restricción de diseño: la Ley 20.009 fue reformada por la Ley 21.234 y la Ley 21.719
  tiene entrada en vigencia diferida; en cada caso debe contrastarse el texto vigente.

## 7. Qué no se hizo

- No se agregó una parte 25 ni se alteró la grilla de 336 clases.
- No se modificaron licencias, identificadores ni la arquitectura de generación.
- No se incluyeron contratos modelo ni asesoría jurídica o financiera: las plantillas formulan preguntas y derivan.
