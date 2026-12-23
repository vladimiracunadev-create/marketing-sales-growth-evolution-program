# -*- coding: utf-8 -*-
"""Importación y representación de un proveedor extranjero: landed cost y margen del representante.

Los Incoterms se modelan de forma CONCEPTUAL: qué componentes de costo incluye el precio del vendedor
y cuáles debe pagar el comprador. Las reglas completas (puntos de entrega, transferencia de riesgo,
seguro mínimo) están en la publicación de la ICC y deben contrastarse con la versión pactada.

Componentes: ``origen`` (hasta el punto de entrega de exportación), ``flete_internacional``, ``seguro``,
``destino`` (puerto a bodega) y ``despacho_aduana`` (trámites de importación). El arancel ad valorem se
calcula sobre el valor CIF = precio de la mercancía + origen + flete internacional + seguro, aunque los pague
el vendedor o el comprador; si el Incoterm es DDP, el vendedor absorbe también arancel y despacho.
IVA se excluye: se asume recuperable como crédito fiscal (contrastar con el régimen del importador).

El precio ingresado es el cotizado BAJO ese Incoterm: sirve para comparar ofertas, no para suponer que
el mismo precio rige en todos los términos (un vendedor que asume más tramos cotiza más alto).

Landed cost por unidad = (precio × unidades + costos a cargo del comprador + arancel si lo paga el comprador) / unidades,
en CLP al tipo de cambio dado.
"""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path
from typing import Dict

from .comisiones import redondear_clp

DATOS = Path(__file__).resolve().parent / "datos"
COMPONENTES = ("origen", "flete_internacional", "seguro", "destino", "despacho_aduana")

# Componentes que quedan incluidos en el precio del vendedor (conceptual).
INCOTERMS: Dict[str, frozenset] = {
    "EXW": frozenset(),
    "FCA": frozenset({"origen"}),
    "FOB": frozenset({"origen"}),
    "CIF": frozenset({"origen", "flete_internacional", "seguro"}),
    "DAP": frozenset({"origen", "flete_internacional", "seguro", "destino"}),
    "DDP": frozenset(COMPONENTES),
}


def cargar(ruta: Path = DATOS / "embarque.json") -> dict:
    with open(ruta, encoding="utf-8") as fh:
        return json.load(fh)


def valor_cif_usd(precio_total_usd: float, costos_usd: Dict[str, float]) -> float:
    return precio_total_usd + costos_usd["origen"] + costos_usd["flete_internacional"] + costos_usd["seguro"]


def costos_a_cargo_comprador(incoterm: str, costos_usd: Dict[str, float]) -> float:
    if incoterm not in INCOTERMS:
        raise ValueError("Incoterm no soportado: " + incoterm)
    return sum(costos_usd[c] for c in COMPONENTES if c not in INCOTERMS[incoterm])


def landed_cost_unitario_clp(incoterm: str, precio_unitario_usd: float, unidades: int, costos_usd: Dict[str, float],
                             arancel: float, tipo_cambio: float) -> int:
    """Costo puesto en bodega por unidad, en CLP enteros (ROUND_HALF_UP)."""
    total_mercaderia = precio_unitario_usd * unidades
    arancel_usd = valor_cif_usd(total_mercaderia, costos_usd) * arancel
    comprador = costos_a_cargo_comprador(incoterm, costos_usd)
    if incoterm != "DDP":
        comprador += arancel_usd
    total_usd = total_mercaderia + comprador
    return redondear_clp(Decimal(str(total_usd)) * Decimal(str(tipo_cambio)) / Decimal(unidades))


def margen_representante(unidades_anuales: int, precio_venta_clp: int, comision: float, gastos_anuales_clp: int) -> Dict[str, float]:
    """Resultado anual del representante que cobra comisión sobre ventas netas y paga sus gastos."""
    ventas = unidades_anuales * precio_venta_clp
    ingreso = ventas * comision
    resultado = ingreso - gastos_anuales_clp
    # unidades necesarias para cubrir gastos: gastos / (precio × comisión)
    equilibrio = gastos_anuales_clp / (precio_venta_clp * comision)
    return {"ventas": ventas, "ingreso_comision": ingreso, "resultado": resultado, "unidades_equilibrio": equilibrio}


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    d = cargar()
    for inc in INCOTERMS:
        lc = landed_cost_unitario_clp(inc, d["precio_unitario_usd"], d["unidades"], d["costos_usd"],
                                      d["arancel_ad_valorem"], d["tipo_cambio_clp_usd"])
        print("{:<4} landed cost unitario: {:>8,} CLP".format(inc, lc).replace(",", "."))
    print(margen_representante(d["unidades_anuales"], d["precio_venta_clp_unitario"], d["comision_representante"],
                               d["gastos_anuales_representante_clp"]))


if __name__ == "__main__":
    main()
