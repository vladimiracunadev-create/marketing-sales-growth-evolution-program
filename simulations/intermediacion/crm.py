# -*- coding: utf-8 -*-
"""CRM mínimo de intermediación comercial (datos sintéticos de Ruta Andina SpA).

Entidades: Proveedor, Representado (relación proveedor-representante con exclusividad y comisión),
Cliente, Oportunidad y Comisión. Incluye:

- ``ETAPAS``: etapas del embudo con probabilidad de cierre sintética (supuesto editable).
- ``forecast_ponderado``: Σ monto × probabilidad de la etapa (excluye ganadas y perdidas).
- ``comision_esperada``: forecast ponderado × comisión % del representado.
- ``validar``: integridad referencial, etapas válidas, montos positivos y regla de exclusividad
  (no puede haber dos representados exclusivos para el mismo proveedor).

Las probabilidades por etapa son supuestos didácticos; en una operación real se calibran con historial.
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Sequence

DATOS = Path(__file__).resolve().parent / "datos"
ETAPAS: Dict[str, float] = {"calificada": 0.10, "propuesta": 0.30, "negociacion": 0.60, "ganada": 1.0, "perdida": 0.0}
ETAPAS_ABIERTAS = ("calificada", "propuesta", "negociacion")


@dataclass(frozen=True)
class Proveedor:
    id: str
    nombre: str
    pais: str = ""


@dataclass(frozen=True)
class Representado:
    id: str
    proveedor_id: str
    exclusividad: bool
    comision_pct: float


@dataclass(frozen=True)
class Cliente:
    id: str
    nombre: str
    sector: str = ""


@dataclass(frozen=True)
class Oportunidad:
    id: str
    cliente_id: str
    representado_id: str
    etapa: str
    monto: int


@dataclass(frozen=True)
class Comision:
    id: str
    oportunidad_id: str
    monto: int
    estado: str


@dataclass
class Crm:
    proveedores: List[Proveedor] = field(default_factory=list)
    representados: List[Representado] = field(default_factory=list)
    clientes: List[Cliente] = field(default_factory=list)
    oportunidades: List[Oportunidad] = field(default_factory=list)
    comisiones: List[Comision] = field(default_factory=list)


def cargar(ruta: Path = DATOS / "crm.json") -> Crm:
    with open(ruta, encoding="utf-8") as fh:
        d = json.load(fh)
    return Crm([Proveedor(**x) for x in d["proveedores"]], [Representado(**x) for x in d["representados"]],
               [Cliente(**x) for x in d["clientes"]], [Oportunidad(**x) for x in d["oportunidades"]],
               [Comision(**x) for x in d["comisiones"]])


def cargar_oportunidades_csv(ruta: Path) -> List[Oportunidad]:
    """Carga oportunidades desde CSV (columnas oportunidad_id, cliente, representado, etapa, monto)."""
    with open(ruta, encoding="utf-8", newline="") as fh:
        return [Oportunidad(f["oportunidad_id"], f["cliente"], f["representado"], f["etapa"], int(f["monto"]))
                for f in csv.DictReader(fh)]


def forecast_ponderado(oportunidades: Sequence[Oportunidad]) -> float:
    return sum(o.monto * ETAPAS[o.etapa] for o in oportunidades if o.etapa in ETAPAS_ABIERTAS)


def comision_esperada(crm: Crm) -> float:
    pct = {r.id: r.comision_pct for r in crm.representados}
    return sum(o.monto * ETAPAS[o.etapa] * pct[o.representado_id] for o in crm.oportunidades if o.etapa in ETAPAS_ABIERTAS)


def validar(crm: Crm) -> List[str]:
    """Devuelve la lista de errores de integridad (vacía si el CRM es consistente)."""
    errores: List[str] = []
    prov = {p.id for p in crm.proveedores}
    rep = {r.id for r in crm.representados}
    cli = {c.id for c in crm.clientes}
    opo = {o.id for o in crm.oportunidades}
    exclusivos: Dict[str, int] = {}
    for r in crm.representados:
        if r.proveedor_id not in prov:
            errores.append("representado {}: proveedor inexistente {}".format(r.id, r.proveedor_id))
        if not 0 <= r.comision_pct <= 1:
            errores.append("representado {}: comisión fuera de [0,1]".format(r.id))
        if r.exclusividad:
            exclusivos[r.proveedor_id] = exclusivos.get(r.proveedor_id, 0) + 1
    for p, n in exclusivos.items():
        if n > 1:
            errores.append("proveedor {}: {} representados exclusivos".format(p, n))
    for o in crm.oportunidades:
        if o.cliente_id not in cli:
            errores.append("oportunidad {}: cliente inexistente {}".format(o.id, o.cliente_id))
        if o.representado_id not in rep:
            errores.append("oportunidad {}: representado inexistente {}".format(o.id, o.representado_id))
        if o.etapa not in ETAPAS:
            errores.append("oportunidad {}: etapa inválida {}".format(o.id, o.etapa))
        if o.monto <= 0:
            errores.append("oportunidad {}: monto no positivo".format(o.id))
    for k in crm.comisiones:
        if k.oportunidad_id not in opo:
            errores.append("comisión {}: oportunidad inexistente {}".format(k.id, k.oportunidad_id))
    return errores


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    crm = cargar()
    print("Errores:", validar(crm) or "ninguno")
    print("Forecast ponderado: {:,.0f} CLP".format(forecast_ponderado(crm.oportunidades)).replace(",", "."))
    print("Comisión esperada: {:,.0f} CLP".format(comision_esperada(crm)).replace(",", "."))


if __name__ == "__main__":
    main()
