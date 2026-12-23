# -*- coding: utf-8 -*-
"""Rentabilidad por cliente y canal de una representación (Ruta Andina SpA, datos sintéticos).

Definiciones:

- Margen de contribución = ingreso − costo directo − comisión − gasto comercial.
- Margen de contribución % = contribución / ingreso.
- Payback (meses) = CAC / contribución mensual; ``None`` si la contribución es ≤ 0.
- Contribución mensual = contribución anual del periodo / ``meses_vida`` del periodo analizado.

Es una simplificación didáctica: no incorpora impuestos, financiamiento ni asignación de costos indirectos.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence

DATOS = Path(__file__).resolve().parent / "datos"


@dataclass(frozen=True)
class Registro:
    cliente: str
    canal: str
    ingreso: int
    costo_directo: int
    comision: int
    gasto_comercial: int
    cac: int
    meses_vida: int = 12

    @property
    def contribucion(self) -> int:
        return self.ingreso - self.costo_directo - self.comision - self.gasto_comercial


def cargar_clientes(ruta: Path = DATOS / "clientes.csv") -> List[Registro]:
    with open(ruta, encoding="utf-8", newline="") as fh:
        return [Registro(f["cliente"], f["canal"], int(f["ingreso"]), int(f["costo_directo"]), int(f["comision"]),
                         int(f["gasto_comercial"]), int(f["cac"]), int(f["meses_vida"])) for f in csv.DictReader(fh)]


def margen_pct(contribucion: int, ingreso: int) -> Optional[float]:
    return None if ingreso == 0 else contribucion / ingreso


def payback_meses(cac: int, contribucion: int, meses: int = 12) -> Optional[float]:
    """Meses para recuperar el CAC con la contribución mensual; None si no se recupera."""
    mensual = contribucion / meses
    return None if mensual <= 0 else cac / mensual


def pnl_por_canal(registros: Sequence[Registro]) -> Dict[str, Dict[str, object]]:
    """P&L agregado por canal con contribución, margen % y payback."""
    canales: Dict[str, Dict[str, object]] = {}
    for r in registros:
        c = canales.setdefault(r.canal, {"ingreso": 0, "costo_directo": 0, "comision": 0, "gasto_comercial": 0,
                                         "cac": 0, "contribucion": 0, "clientes": 0, "meses": r.meses_vida})
        c["ingreso"] += r.ingreso
        c["costo_directo"] += r.costo_directo
        c["comision"] += r.comision
        c["gasto_comercial"] += r.gasto_comercial
        c["cac"] += r.cac
        c["contribucion"] += r.contribucion
        c["clientes"] += 1
    for c in canales.values():
        c["margen_pct"] = margen_pct(c["contribucion"], c["ingreso"])
        c["payback_meses"] = payback_meses(c["cac"], c["contribucion"], c["meses"])
    return canales


def pnl_por_cliente(registros: Sequence[Registro]) -> Dict[str, Dict[str, object]]:
    return {r.cliente: {"canal": r.canal, "contribucion": r.contribucion, "margen_pct": margen_pct(r.contribucion, r.ingreso),
                        "payback_meses": payback_meses(r.cac, r.contribucion, r.meses_vida)} for r in registros}


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("P&L por canal (CLP, datos sintéticos)")
    for canal, d in sorted(pnl_por_canal(cargar_clientes()).items()):
        pb = "sin recuperación" if d["payback_meses"] is None else "{:.1f} meses".format(d["payback_meses"])
        print("{:<14} contribución={:>10,} margen={:>6.1%} payback={}".format(
            canal, d["contribucion"], d["margen_pct"], pb).replace(",", "."))


if __name__ == "__main__":
    main()
