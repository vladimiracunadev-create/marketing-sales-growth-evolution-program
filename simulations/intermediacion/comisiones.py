# -*- coding: utf-8 -*-
"""Motor reproducible de comisiones para un representante comercial (Ruta Andina SpA, datos sintéticos).

Qué hace: dadas reglas de remuneración y ventas, calcula la comisión de cada venta, la reversión
(clawback) por devoluciones dentro de una ventana, y el neto por representante.

Tipos de regla soportados (columna ``tipo``):

- ``fija``: ``monto_fijo`` por venta.
- ``porcentual``: ``tasa`` × monto de la venta.
- ``escalonada_marginal``: cada tramo del acumulado paga su propia tasa (como un impuesto marginal).
- ``escalonada_retroactiva``: el acumulado completo paga la tasa del tramo alcanzado.
- ``margen``: ``tasa`` × (monto − costo); el intermediario retiene parte del margen.
- ``honorario``: ``monto_fijo`` (tarifa por hora) × ``unidades`` (horas).
- ``retainer``: ``monto_fijo`` (cuota mensual) × ``unidades`` (meses).
- ``success_fee``: ``tasa`` × monto, solo si el monto alcanza el ``umbral``.
- ``renovacion``: ``tasa`` × monto, solo si la venta es renovación.
- ``bono``: ``monto_fijo`` una vez por representante si la suma de montos de la regla alcanza ``umbral``.

Redondeo documentado: todos los cálculos usan ``Decimal`` y se redondean a pesos enteros
(CLP) con ``ROUND_HALF_UP`` por venta. Las ventas se procesan ordenadas por (fecha, venta_id),
de modo que el resultado es determinista.

Reversión: si ``devuelto`` > 0 y ``dias_hasta_devolucion`` ≤ ``ventana_reversion_dias`` de la regla,
se revierte la comisión proporcional: comisión × devuelto / monto (redondeada).

Ejecución: ``python -m simulations.intermediacion.comisiones``.
"""

from __future__ import annotations

import csv
import random
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from . import SEMILLA

DATOS = Path(__file__).resolve().parent / "datos"
TIPOS = ("fija", "porcentual", "escalonada_marginal", "escalonada_retroactiva", "margen",
         "honorario", "retainer", "success_fee", "renovacion", "bono")

Tramo = Tuple[Decimal, Optional[Decimal], Decimal]  # desde, hasta (None = sin tope), tasa


def redondear_clp(valor: Decimal) -> int:
    """Redondea a pesos enteros con ROUND_HALF_UP (0,5 sube)."""
    return int(Decimal(valor).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


@dataclass(frozen=True)
class Regla:
    regla_id: str
    tipo: str
    descripcion: str = ""
    tasa: Decimal = Decimal("0")
    monto_fijo: int = 0
    tramos: Tuple[Tramo, ...] = ()
    umbral: int = 0
    ventana_reversion_dias: int = 0


@dataclass(frozen=True)
class Venta:
    venta_id: str
    fecha: str
    representante: str
    regla_id: str
    monto: int
    costo: int = 0
    unidades: int = 1
    es_renovacion: bool = False
    devuelto: int = 0
    dias_hasta_devolucion: int = 0


@dataclass
class Linea:
    venta_id: str
    representante: str
    regla_id: str
    bruta: int
    reversion: int = 0

    @property
    def neta(self) -> int:
        return self.bruta - self.reversion


@dataclass
class Liquidacion:
    lineas: List[Linea] = field(default_factory=list)

    def por_representante(self) -> Dict[str, int]:
        total: Dict[str, int] = {}
        for ln in self.lineas:
            total[ln.representante] = total.get(ln.representante, 0) + ln.neta
        return total

    @property
    def total_neto(self) -> int:
        return sum(ln.neta for ln in self.lineas)

    @property
    def total_reversion(self) -> int:
        return sum(ln.reversion for ln in self.lineas)


def parsear_tramos(texto: str) -> Tuple[Tramo, ...]:
    """Convierte ``'0:1000000:0.05|1000000::0.08'`` en tramos (desde, hasta, tasa)."""
    if not texto.strip():
        return ()
    tramos: List[Tramo] = []
    for parte in texto.split("|"):
        desde, hasta, tasa = parte.split(":")
        tramos.append((Decimal(desde), Decimal(hasta) if hasta else None, Decimal(tasa)))
    return tuple(tramos)


def cargar_reglas(ruta: Path) -> Dict[str, Regla]:
    """Carga reglas desde CSV y valida el tipo."""
    reglas: Dict[str, Regla] = {}
    with open(ruta, encoding="utf-8", newline="") as fh:
        for f in csv.DictReader(fh):
            if f["tipo"] not in TIPOS:
                raise ValueError("tipo de regla desconocido: " + f["tipo"])
            reglas[f["regla_id"]] = Regla(
                regla_id=f["regla_id"], tipo=f["tipo"], descripcion=f.get("descripcion", ""),
                tasa=Decimal(f["tasa"] or "0"), monto_fijo=int(f["monto_fijo"] or 0),
                tramos=parsear_tramos(f.get("tramos", "")), umbral=int(f["umbral"] or 0),
                ventana_reversion_dias=int(f["ventana_reversion_dias"] or 0))
    return reglas


def cargar_ventas(ruta: Path) -> List[Venta]:
    ventas: List[Venta] = []
    with open(ruta, encoding="utf-8", newline="") as fh:
        for f in csv.DictReader(fh):
            ventas.append(Venta(
                venta_id=f["venta_id"], fecha=f["fecha"], representante=f["representante"],
                regla_id=f["regla_id"], monto=int(f["monto"]), costo=int(f["costo"] or 0),
                unidades=int(f["unidades"] or 1), es_renovacion=f["es_renovacion"].strip().lower() in ("1", "si", "true"),
                devuelto=int(f["devuelto"] or 0), dias_hasta_devolucion=int(f["dias_hasta_devolucion"] or 0)))
    return ventas


def _escalonada_marginal(acumulado: Decimal, tramos: Sequence[Tramo]) -> Decimal:
    total = Decimal("0")
    for desde, hasta, tasa in tramos:
        tope = acumulado if hasta is None else min(acumulado, hasta)
        if tope > desde:
            total += (tope - desde) * tasa
    return total


def _escalonada_retroactiva(acumulado: Decimal, tramos: Sequence[Tramo]) -> Decimal:
    tasa_vigente = Decimal("0")
    for desde, _hasta, tasa in tramos:
        if acumulado > desde:
            tasa_vigente = tasa
    return acumulado * tasa_vigente


def comision_bruta(regla: Regla, venta: Venta, acumulado_previo: int = 0) -> Decimal:
    """Comisión bruta sin redondear de una venta (los tipos escalonados usan el acumulado)."""
    t = regla.tipo
    if t == "fija":
        return Decimal(regla.monto_fijo)
    if t == "porcentual":
        return Decimal(venta.monto) * regla.tasa
    if t == "margen":
        return Decimal(venta.monto - venta.costo) * regla.tasa
    if t in ("honorario", "retainer"):
        return Decimal(regla.monto_fijo * venta.unidades)
    if t == "success_fee":
        return Decimal(venta.monto) * regla.tasa if venta.monto >= regla.umbral else Decimal("0")
    if t == "renovacion":
        return Decimal(venta.monto) * regla.tasa if venta.es_renovacion else Decimal("0")
    if t in ("escalonada_marginal", "escalonada_retroactiva"):
        f = _escalonada_marginal if t == "escalonada_marginal" else _escalonada_retroactiva
        despues = Decimal(acumulado_previo + venta.monto)
        return f(despues, regla.tramos) - f(Decimal(acumulado_previo), regla.tramos)
    return Decimal("0")  # bono: se liquida a nivel de representante


def liquidar(reglas: Dict[str, Regla], ventas: Sequence[Venta]) -> Liquidacion:
    """Liquida ventas de forma determinista: orden (fecha, venta_id), redondeo por venta."""
    liq = Liquidacion()
    acumulado: Dict[Tuple[str, str], int] = {}
    montos_bono: Dict[Tuple[str, str], int] = {}
    for v in sorted(ventas, key=lambda x: (x.fecha, x.venta_id)):
        if v.regla_id not in reglas:
            raise KeyError("venta {} usa regla inexistente {}".format(v.venta_id, v.regla_id))
        r = reglas[v.regla_id]
        clave = (v.representante, r.regla_id)
        previo = acumulado.get(clave, 0)
        bruta = redondear_clp(comision_bruta(r, v, previo))
        acumulado[clave] = previo + v.monto
        montos_bono[clave] = montos_bono.get(clave, 0) + v.monto
        reversion = 0
        if v.devuelto > 0 and v.dias_hasta_devolucion <= r.ventana_reversion_dias and v.monto > 0:
            reversion = redondear_clp(Decimal(bruta) * Decimal(min(v.devuelto, v.monto)) / Decimal(v.monto))
        liq.lineas.append(Linea(v.venta_id, v.representante, r.regla_id, bruta, reversion))
    for (rep, rid), suma in sorted(montos_bono.items()):
        r = reglas[rid]
        if r.tipo == "bono" and suma >= r.umbral:
            liq.lineas.append(Linea("BONO-" + rid, rep, rid, r.monto_fijo, 0))
    return liq


def generar_ventas_sinteticas(n: int, semilla: int = SEMILLA) -> List[Venta]:
    """Ventas sintéticas reproducibles: misma semilla, mismas ventas."""
    azar = random.Random(semilla)
    ventas = []
    for i in range(1, n + 1):
        ventas.append(Venta("S{:03d}".format(i), "2024-{:02d}-{:02d}".format(azar.randint(1, 6), azar.randint(1, 28)),
                            azar.choice(["R1", "R2"]), "R01", azar.randrange(200000, 2000001, 50000)))
    return ventas


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    reglas = cargar_reglas(DATOS / "reglas_comisiones.csv")
    ventas = cargar_ventas(DATOS / "ventas.csv")
    liq = liquidar(reglas, ventas)
    print("Liquidación de comisiones (Ruta Andina SpA, datos sintéticos; CLP, ROUND_HALF_UP por venta)")
    for ln in liq.lineas:
        print("{:<10} {:<4} {:<4} bruta={:>9,} reversión={:>8,} neta={:>9,}".format(
            ln.venta_id, ln.representante, ln.regla_id, ln.bruta, ln.reversion, ln.neta).replace(",", "."))
    for rep, total in sorted(liq.por_representante().items()):
        print("Neto {}: {:,}".format(rep, total).replace(",", "."))
    print("Total neto: {:,}".format(liq.total_neto).replace(",", "."))


if __name__ == "__main__":
    main()
