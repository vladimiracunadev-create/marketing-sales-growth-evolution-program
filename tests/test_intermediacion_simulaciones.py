# -*- coding: utf-8 -*-
"""Pruebas de las simulaciones de intermediación comercial, verificadas con cálculos a mano."""

import csv
import random
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from simulations.intermediacion import comisiones as cm  # noqa: E402
from simulations.intermediacion import crm, internacional, proveedores, rentabilidad, venta_financiera  # noqa: E402

PLANTILLAS = ROOT / "templates" / "intermediation"


@pytest.fixture(scope="module")
def reglas():
    return cm.cargar_reglas(cm.DATOS / "reglas_comisiones.csv")


def venta(**kw):
    base = dict(venta_id="X1", fecha="2024-01-01", representante="R1", regla_id="R01", monto=1000000)
    base.update(kw)
    return cm.Venta(**base)


def una(reglas, v, previo=0):
    return cm.redondear_clp(cm.comision_bruta(reglas[v.regla_id], v, previo))


# ---- comisiones ----
def test_redondeo_half_up_no_es_bancario():
    assert [cm.redondear_clp(Decimal(x)) for x in ("0.5", "1.5", "2.5")] == [1, 2, 3]


def test_porcentual_8_por_ciento_de_un_millon(reglas):
    assert una(reglas, venta()) == 80000


def test_comision_fija_por_venta(reglas):
    assert una(reglas, venta(regla_id="R02", monto=300000)) == 25000


def test_escalonada_marginal_acumula_por_tramos(reglas):
    # acumulado 800.000 -> 2.300.000: 40.000 y luego 50.000 + 1.300.000 x 8 % - 40.000 = 114.000
    assert una(reglas, venta(regla_id="R03", monto=800000)) == 40000
    assert una(reglas, venta(regla_id="R03", monto=1500000), previo=800000) == 114000


def test_escalonada_retroactiva_paga_tasa_alcanzada_sobre_todo(reglas):
    # 2.300.000 x 8 % = 184.000 menos los 40.000 ya pagados
    assert una(reglas, venta(regla_id="R04", monto=1500000), previo=800000) == 144000


def test_retroactiva_cuesta_mas_que_marginal_al_cruzar_tramo(reglas):
    v = venta(monto=1500000)
    marginal = una(reglas, venta(regla_id="R03", monto=1500000), 800000)
    retro = una(reglas, venta(regla_id="R04", monto=1500000), 800000)
    assert retro - marginal == 30000 and v.monto == 1500000


def test_margen_de_intermediacion_es_mitad_del_margen(reglas):
    assert una(reglas, venta(regla_id="R05", monto=1200000, costo=900000)) == 150000


def test_honorario_por_horas_y_retainer_por_meses(reglas):
    assert una(reglas, venta(regla_id="R06", monto=0, unidades=10)) == 450000
    assert una(reglas, venta(regla_id="R07", monto=0, unidades=3)) == 1800000


def test_success_fee_solo_si_supera_umbral(reglas):
    assert una(reglas, venta(regla_id="R08", monto=6000000)) == 600000
    assert una(reglas, venta(regla_id="R08", monto=4000000)) == 0


def test_comision_por_renovacion_solo_si_renueva(reglas):
    assert una(reglas, venta(regla_id="R09", monto=2000000, es_renovacion=True)) == 60000
    assert una(reglas, venta(regla_id="R09", monto=2000000)) == 0


def test_bono_solo_al_alcanzar_el_objetivo(reglas):
    v = [venta(venta_id="A", regla_id="R10", monto=5000000), venta(venta_id="B", regla_id="R10", monto=4000000)]
    assert cm.liquidar(reglas, v).total_neto == 400000
    assert cm.liquidar(reglas, v[:1]).total_neto == 0


def test_reversion_total_dentro_de_ventana(reglas):
    liq = cm.liquidar(reglas, [venta(devuelto=1000000, dias_hasta_devolucion=20)])
    assert (liq.lineas[0].bruta, liq.lineas[0].reversion, liq.lineas[0].neta) == (80000, 80000, 0)


def test_reversion_parcial_es_proporcional(reglas):
    liq = cm.liquidar(reglas, [venta(devuelto=250000, dias_hasta_devolucion=10)])
    assert liq.total_reversion == 20000 and liq.total_neto == 60000


def test_sin_reversion_fuera_de_ventana(reglas):
    assert cm.liquidar(reglas, [venta(devuelto=100000, dias_hasta_devolucion=61)]).total_reversion == 0


def test_liquidacion_de_los_datos_de_ejemplo(reglas):
    liq = cm.liquidar(reglas, cm.cargar_ventas(cm.DATOS / "ventas.csv"))
    assert liq.por_representante() == {"R1": 1351000, "R2": 2584000}
    assert liq.total_neto == 3935000 and liq.total_reversion == 40000


def test_liquidacion_es_independiente_del_orden_de_entrada(reglas):
    ventas = cm.cargar_ventas(cm.DATOS / "ventas.csv")
    barajadas = ventas[:]
    random.Random(1).shuffle(barajadas)
    assert cm.liquidar(reglas, ventas).por_representante() == cm.liquidar(reglas, barajadas).por_representante()


def test_ventas_sinteticas_reproducibles_con_semilla():
    assert cm.generar_ventas_sinteticas(5) == cm.generar_ventas_sinteticas(5)
    assert cm.generar_ventas_sinteticas(5, 1) != cm.generar_ventas_sinteticas(5, 2)


def test_regla_inexistente_y_tipo_invalido(reglas, tmp_path):
    with pytest.raises(KeyError):
        cm.liquidar(reglas, [venta(regla_id="ZZ")])
    malo = tmp_path / "r.csv"
    malo.write_text("regla_id,tipo,descripcion,tasa,monto_fijo,tramos,umbral,ventana_reversion_dias\n"
                    "X,magica,,0,0,,0,0\n", encoding="utf-8")
    with pytest.raises(ValueError):
        cm.cargar_reglas(malo)


def test_plantilla_de_reglas_es_cargable_y_cubre_todos_los_tipos(reglas):
    de_plantilla = cm.cargar_reglas(PLANTILLAS / "comisiones-reglas.csv")
    assert set(de_plantilla) == set(reglas) and len(de_plantilla) >= 6
    assert {r.tipo for r in de_plantilla.values()} == set(cm.TIPOS)


def test_cli_de_comisiones_imprime_total():
    r = subprocess.run([sys.executable, "-m", "simulations.intermediacion.comisiones"], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0 and "3.935.000" in r.stdout


# ---- rentabilidad ----
def test_contribucion_de_un_cliente():
    r = rentabilidad.cargar_clientes()[0]  # 2.400.000 - 900.000 - 192.000 - 150.000
    assert r.contribucion == 1158000
    assert rentabilidad.margen_pct(r.contribucion, r.ingreso) == pytest.approx(0.4825)


def test_pnl_por_canal_representante_y_directo():
    canales = rentabilidad.pnl_por_canal(rentabilidad.cargar_clientes())
    assert canales["representante"]["contribucion"] == 3070000
    assert canales["representante"]["payback_meses"] == pytest.approx(1500000 / (3070000 / 12))
    assert canales["directo"]["contribucion"] == 1750000
    assert canales["directo"]["payback_meses"] == pytest.approx(2700000 / (1750000 / 12))


def test_payback_sin_contribucion_positiva_es_none():
    assert rentabilidad.payback_meses(100000, -5000) is None
    assert rentabilidad.payback_meses(120000, 120000, 12) == pytest.approx(12.0)


# ---- crm ----
def test_forecast_ponderado_y_comision_esperada():
    c = crm.cargar()
    assert crm.forecast_ponderado(c.oportunidades) == pytest.approx(3700000)  # 600.000 + 3.000.000 + 100.000
    assert crm.comision_esperada(c) == pytest.approx(293000)  # 48.000 + 240.000 + 5.000


def test_crm_de_ejemplo_es_valido_y_detecta_errores():
    c = crm.cargar()
    assert crm.validar(c) == []
    c.oportunidades.append(crm.Oportunidad("O9", "C9", "RP1", "magica", -5))
    c.representados.append(crm.Representado("RP3", "P1", True, 0.1))
    errores = " | ".join(crm.validar(c))
    assert "cliente inexistente C9" in errores and "etapa inválida" in errores
    assert "monto no positivo" in errores and "2 representados exclusivos" in errores


def test_plantilla_crm_carga_y_pondera():
    ops = crm.cargar_oportunidades_csv(PLANTILLAS / "crm-intermediacion-modelo.csv")
    assert len(ops) >= 6
    assert crm.forecast_ponderado(ops) == pytest.approx(4450000)  # 600.000 + 3.000.000 + 100.000 + 750.000


# ---- proveedores ----
def test_puntajes_ponderados_a_mano():
    criterios, pesos, provs, notas = proveedores.cargar_matriz()
    p = proveedores.puntajes(pesos, notas, provs)
    assert p["pos_alfa"] == pytest.approx(4.05) and p["pos_gamma"] == pytest.approx(3.70)
    assert p["pos_beta"] == pytest.approx(3.55)
    assert proveedores.ranking(pesos, notas, provs)[0][0] == "pos_alfa" and len(criterios) == 6


def test_normalizacion_de_pesos():
    assert proveedores.normalizar([2, 2]) == [0.5, 0.5]
    with pytest.raises(ValueError):
        proveedores.normalizar([0, 0])


def test_sensibilidad_detecta_decision_fragil():
    notas, provs, pesos = [[5, 1], [1, 5]], ["A", "B"], [0.6, 0.4]
    assert proveedores.ranking(pesos, notas, provs)[0] == ("A", pytest.approx(3.4))
    assert proveedores.es_robusta(pesos, notas, provs, delta=0.1) is True
    assert proveedores.es_robusta(pesos, notas, provs, delta=0.3) is False


def test_plantilla_de_matriz_coincide_con_datos():
    assert proveedores.cargar_matriz(PLANTILLAS / "matriz-seleccion-proveedores.csv") == proveedores.cargar_matriz()


# ---- venta financiera ----
CREDITO = venta_financiera.Credito(1200000, 0.02, 12, 24000, 3000, 6000)


def test_cuota_francesa_y_caso_sin_interes():
    assert venta_financiera.cuota(CREDITO) == pytest.approx(113472, abs=1)
    assert venta_financiera.cuota(venta_financiera.Credito(1200000, 0.0, 12)) == pytest.approx(100000)


def test_costo_total_suma_todos_los_cargos():
    sin_interes = venta_financiera.Credito(1200000, 0.0, 12, 24000, 3000, 6000)
    assert venta_financiera.costo_total(sin_interes) == pytest.approx(1266000)  # 1.2M + 36.000 + 24.000 + 6.000
    assert venta_financiera.ficha_divulgacion(CREDITO)["costo_total_credito"] == 1427658


def test_cae_es_cero_sin_costos_y_supera_la_tasa_nominal_con_cargos():
    assert venta_financiera.cae(venta_financiera.Credito(1200000, 0.0, 12)) == pytest.approx(0.0, abs=1e-9)
    assert venta_financiera.cae(CREDITO) > 1.02 ** 12 - 1
    assert venta_financiera.cae(CREDITO) == pytest.approx(0.4006, abs=0.001)


def test_rechazo_responsable_y_continuidad():
    credito, clientes = venta_financiera.cargar()
    d = {c.id: venta_financiera.evaluar_adecuacion(credito, c) for c in clientes}
    assert d["CL1"]["decision"] == "continuar" and d["CL1"]["carga"] == pytest.approx(0.2405, abs=1e-4)
    assert d["CL2"]["decision"] == "rechazar" and "carga financiera" in d["CL2"]["motivos"][0]
    assert d["CL3"]["decision"] == "rechazar" and len(d["CL3"]["motivos"]) == 2


def test_ficha_declara_que_no_es_asesoria():
    assert "no constituye asesoría financiera autorizada" in venta_financiera.ficha_divulgacion(CREDITO)["advertencia"]


# ---- internacional ----
def _lc(inc):
    d = internacional.cargar()
    return internacional.landed_cost_unitario_clp(inc, d["precio_unitario_usd"], d["unidades"], d["costos_usd"],
                                                  d["arancel_ad_valorem"], d["tipo_cambio_clp_usd"])


def test_landed_cost_exw_y_ddp_a_mano():
    # EXW: (50.000 + 4.200 + 6 % x 53.100) USD x 900 / 1.000 = 51.647
    assert _lc("EXW") == 51647
    assert _lc("DDP") == 45000  # el vendedor absorbe todo: solo el precio


def test_landed_cost_cif_excluye_fletes_y_seguro_del_comprador():
    # 50.000 + 700 + 400 + 3.186 = 54.286 USD x 0,9 = 48.857
    assert _lc("CIF") == 48857


def test_incoterm_desconocido_falla():
    with pytest.raises(ValueError):
        _lc("XYZ")


def test_margen_del_representante_y_equilibrio():
    m = internacional.margen_representante(4000, 70000, 0.05, 6000000)
    assert m["ingreso_comision"] == pytest.approx(14000000) and m["resultado"] == pytest.approx(8000000)
    assert m["unidades_equilibrio"] == pytest.approx(6000000 / 3500)


# ---- datos y plantillas ----
def test_datos_sinteticos_declaran_su_naturaleza():
    for nombre in ("crm.json", "credito_consumo.json", "embarque.json"):
        assert "sint" in (ROOT / "simulations/intermediacion/datos" / nombre).read_text(encoding="utf-8").lower()


def test_plantillas_completas_y_sin_marcadores():
    esperadas = {"agente-comercial-plan.md", "contrato-agencia-checklist.md", "comisiones-reglas.csv",
                 "crm-intermediacion-modelo.csv", "matriz-seleccion-proveedores.csv", "plan-ventas-bancarias.md",
                 "ficha-divulgacion-producto-financiero.md", "registro-conflictos-interes.csv",
                 "plan-representacion-internacional.md", "propuesta-comercial.md"}
    assert esperadas == {p.name for p in PLANTILLAS.iterdir()}
    for p in PLANTILLAS.iterdir():
        texto = p.read_text(encoding="utf-8")
        assert not re.search(r"TODO|FIXME|lorem ipsum", texto), p.name
        if p.suffix == ".md":
            assert "No sustituye asesoría jurídica ni financiera autorizada" in texto, p.name
        else:
            filas = list(csv.reader(p.open(encoding="utf-8")))
            assert len(filas) - 1 >= 6 and len({len(f) for f in filas}) == 1, p.name
