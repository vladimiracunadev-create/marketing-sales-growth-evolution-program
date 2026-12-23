# -*- coding: utf-8 -*-
"""Simulaciones de intermediación comercial (Ruta Andina SpA, datos sintéticos).

Módulos sin dependencias externas:

- ``comisiones``: motor reproducible de comisiones, honorarios y reversiones.
- ``rentabilidad``: P&L por cliente y canal, payback y margen de contribución.
- ``crm``: modelo de datos de intermediación, forecast ponderado y validaciones.
- ``proveedores``: matriz ponderada de selección comparada con sensibilidad.
- ``venta_financiera``: costo total de un crédito sintético y rechazo responsable.
- ``internacional``: landed cost con Incoterms (conceptual) y margen del representante.

Todos los datos son sintéticos; no sustituyen asesoría jurídica ni financiera autorizada.
"""

SEMILLA = 20240617
