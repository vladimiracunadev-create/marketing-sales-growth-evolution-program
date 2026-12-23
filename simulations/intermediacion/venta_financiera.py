# -*- coding: utf-8 -*-
"""Venta financiera responsable: costo total de un crédito de consumo sintético y rechazo responsable.

La teoría financiera (valor del tiempo, amortización, riesgo de crédito, regulación bancaria) NO se
desarrolla aquí: se remite al programa ``finance-and-banking-evolution-program``. Este módulo solo
ejercita la comunicación clara de costos y la decisión de no vender.

Definiciones usadas (sistema de amortización francés, cuota constante):

- cuota = P·i / (1 − (1+i)^−n), con i tasa mensual y n plazo en meses.
- costo total del crédito (CTC) = suma de cuotas + seguros + comisión de apertura + gastos operacionales
  (las comisiones y gastos se suman completos, sin ocultar ninguno).
- CAE (costo anual equivalente) = (1 + TIR mensual)^12 − 1, con TIR sobre el flujo real que recibe el
  cliente (monto − comisión − gastos) y paga (cuota + seguro). Se obtiene por bisección.

Adecuación: la regla sintética exige (a) necesidad declarada, (b) que el cliente entienda los costos,
(c) carga financiera (cuotas existentes + nueva cuota + seguro) ≤ 30 % del ingreso. Si falla, la decisión
es ``rechazar`` con los motivos: no se empuja la venta.

Una ficha de divulgación no es asesoría financiera autorizada; la regla de adecuación es didáctica.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

DATOS = Path(__file__).resolve().parent / "datos"
LIMITE_CARGA = 0.30


@dataclass(frozen=True)
class Credito:
    monto: int
    tasa_mensual: float
    plazo_meses: int
    comision_apertura: int = 0
    seguro_mensual: int = 0
    gastos_operacionales: int = 0


@dataclass(frozen=True)
class Cliente:
    id: str
    ingreso_mensual: int
    deudas_mensuales: int
    necesidad_declarada: str
    entiende_costos: bool


def cuota(c: Credito) -> float:
    i, n = c.tasa_mensual, c.plazo_meses
    if i == 0:
        return c.monto / n
    return c.monto * i / (1 - (1 + i) ** -n)


def costo_total(c: Credito) -> float:
    """Total pagado por el cliente: cuotas + seguros + comisión de apertura + gastos."""
    return cuota(c) * c.plazo_meses + c.seguro_mensual * c.plazo_meses + c.comision_apertura + c.gastos_operacionales


def intereses(c: Credito) -> float:
    return cuota(c) * c.plazo_meses - c.monto


def cae(c: Credito) -> float:
    """CAE por bisección de la TIR mensual del flujo neto del cliente."""
    recibe = c.monto - c.comision_apertura - c.gastos_operacionales
    paga = cuota(c) + c.seguro_mensual

    def valor(r: float) -> float:
        return sum(paga / (1 + r) ** k for k in range(1, c.plazo_meses + 1)) - recibe

    bajo, alto = 0.0, 1.0
    for _ in range(200):
        medio = (bajo + alto) / 2
        if valor(medio) > 0:
            bajo = medio
        else:
            alto = medio
    return (1 + (bajo + alto) / 2) ** 12 - 1


def ficha_divulgacion(c: Credito) -> Dict[str, object]:
    """Datos que el cliente debe ver antes de decidir, con cada costo por separado."""
    return {
        "monto_solicitado": c.monto, "plazo_meses": c.plazo_meses, "tasa_mensual": c.tasa_mensual,
        "cuota_mensual": round(cuota(c)), "seguro_mensual": c.seguro_mensual,
        "comision_apertura": c.comision_apertura, "gastos_operacionales": c.gastos_operacionales,
        "intereses_totales": round(intereses(c)), "costo_total_credito": round(costo_total(c)),
        "cae": round(cae(c), 4),
        "advertencia": "Ficha informativa sintética; no constituye asesoría financiera autorizada.",
    }


def evaluar_adecuacion(c: Credito, cliente: Cliente, limite: float = LIMITE_CARGA) -> Dict[str, object]:
    motivos: List[str] = []
    if not cliente.necesidad_declarada.strip():
        motivos.append("sin necesidad declarada")
    if not cliente.entiende_costos:
        motivos.append("el cliente no comprende los costos")
    carga = (cliente.deudas_mensuales + cuota(c) + c.seguro_mensual) / cliente.ingreso_mensual
    if carga > limite:
        motivos.append("carga financiera {:.1%} supera {:.0%}".format(carga, limite))
    return {"cliente": cliente.id, "carga": carga, "decision": "rechazar" if motivos else "continuar", "motivos": motivos}


def cargar(ruta: Path = DATOS / "credito_consumo.json"):
    with open(ruta, encoding="utf-8") as fh:
        d = json.load(fh)
    producto = {k: v for k, v in d["producto"].items() if k != "nombre"}
    return Credito(**producto), [Cliente(**x) for x in d["clientes"]]


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    credito, clientes = cargar()
    for k, v in ficha_divulgacion(credito).items():
        print("{}: {}".format(k, v))
    for cl in clientes:
        print(evaluar_adecuacion(credito, cl))


if __name__ == "__main__":
    main()
