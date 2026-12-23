# -*- coding: utf-8 -*-
"""Selección comparada de proveedores con matriz ponderada y análisis de sensibilidad.

Puntaje de un proveedor = Σ peso_normalizado × nota (escala 1 a 5). Los pesos se normalizan para sumar 1.

Sensibilidad: para cada criterio se varía su peso en ±``delta`` (absoluto, sin bajar de 0), se renormalizan
los pesos y se registra el ganador. Si el ganador cambia, la decisión es frágil respecto de ese criterio.

La matriz apoya una decisión; no la reemplaza: costo, calidad y riesgo requieren evidencia verificable.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

DATOS = Path(__file__).resolve().parent / "datos"
Matriz = Tuple[List[str], List[float], List[str], List[List[float]]]  # criterios, pesos, proveedores, notas[criterio][prov]


def cargar_matriz(ruta: Path = DATOS / "proveedores.csv") -> Matriz:
    with open(ruta, encoding="utf-8", newline="") as fh:
        lector = csv.reader(fh)
        cab = next(lector)
        provs = cab[2:]
        criterios, pesos, notas = [], [], []
        for fila in lector:
            criterios.append(fila[0])
            pesos.append(float(fila[1]))
            notas.append([float(x) for x in fila[2:]])
    return criterios, pesos, provs, notas


def normalizar(pesos: Sequence[float]) -> List[float]:
    total = sum(pesos)
    if total <= 0:
        raise ValueError("la suma de pesos debe ser positiva")
    return [p / total for p in pesos]


def puntajes(pesos: Sequence[float], notas: Sequence[Sequence[float]], proveedores: Sequence[str]) -> Dict[str, float]:
    w = normalizar(pesos)
    return {prov: sum(w[i] * notas[i][j] for i in range(len(w))) for j, prov in enumerate(proveedores)}


def ranking(pesos: Sequence[float], notas: Sequence[Sequence[float]], proveedores: Sequence[str]) -> List[Tuple[str, float]]:
    p = puntajes(pesos, notas, proveedores)
    return sorted(p.items(), key=lambda kv: (-kv[1], kv[0]))


def sensibilidad(pesos: Sequence[float], notas: Sequence[Sequence[float]], proveedores: Sequence[str],
                 delta: float = 0.10) -> Dict[str, Dict[str, str]]:
    """Ganador al subir y bajar ``delta`` el peso de cada criterio (índice del criterio como clave)."""
    resultado: Dict[str, Dict[str, str]] = {}
    for i in range(len(pesos)):
        fila: Dict[str, str] = {}
        for etiqueta, signo in (("sube", 1), ("baja", -1)):
            w = list(pesos)
            w[i] = max(0.0, w[i] + signo * delta)
            fila[etiqueta] = ranking(w, notas, proveedores)[0][0]
        resultado[str(i)] = fila
    return resultado


def es_robusta(pesos, notas, proveedores, delta: float = 0.10) -> bool:
    base = ranking(pesos, notas, proveedores)[0][0]
    return all(g == base for fila in sensibilidad(pesos, notas, proveedores, delta).values() for g in fila.values())


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    criterios, pesos, provs, notas = cargar_matriz()
    print("Ranking (datos sintéticos):")
    for prov, pts in ranking(pesos, notas, provs):
        print("  {:<10} {:.3f}".format(prov, pts))
    for i, fila in sensibilidad(pesos, notas, provs).items():
        print("  {:<42} sube->{:<9} baja->{}".format(criterios[int(i)], fila["sube"], fila["baja"]))
    print("Decisión robusta:", es_robusta(pesos, notas, provs))


if __name__ == "__main__":
    main()
