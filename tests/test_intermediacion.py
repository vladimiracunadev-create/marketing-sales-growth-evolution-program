# -*- coding: utf-8 -*-
"""Cobertura y coherencia de la especialización de intermediación comercial y venta especializada."""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from spec import bibliografia, normas  # noqa: E402
from spec.ampliaciones_intermediacion import AMPLIACIONES_INTERMEDIACION  # noqa: E402
from spec.intermediacion import (CASOS, ESPECIALIZACION, LABS, NIVELES, ROLES_RUTA)  # noqa: E402
from spec.intermediacion_clases import CLASES  # noqa: E402

SALIDA = ROOT / "curriculum" / "specializations" / ESPECIALIZACION["slug"]
MINIMO_CLASE = 5000


def palabras(ruta):
    return len(Path(ruta).read_text(encoding="utf-8").split())


def test_cantidades_de_la_especializacion():
    assert len(CLASES) == 12
    assert len(LABS) == 10
    assert len(CASOS) == 8
    assert len(ROLES_RUTA) == 16
    assert len(NIVELES) == 5
    assert sum(1 for c in CASOS if c.get("real")) >= 1


def test_la_grilla_del_curriculo_no_cambia():
    clases = [p for p in (ROOT / "curriculum").glob("part-*/class-*.md")]
    assert len(clases) == 336
    assert not list(SALIDA.glob("class-*.md"))


def test_cada_clase_cumple_el_estandar():
    for c in CLASES:
        archivo = SALIDA / "clase-{}-{}.md".format(c["n"], c["slug"])
        assert archivo.exists(), archivo
        assert palabras(archivo) >= MINIMO_CLASE, (archivo.name, palabras(archivo))
        texto = archivo.read_text(encoding="utf-8")
        for seccion in ("## 🔤 Definiciones", "**Definición simple.**", "**Definición formal.**",
                        "## 🧮 Ejemplo resuelto", "## 🧮 Segundo ejemplo resuelto", "## 💻 Código reproducible",
                        "## 📈 Casos progresivos", "## 🔬 Laboratorio", "## ✍️ Ejercicios",
                        "## ⚠️ Errores habituales", "## ✅ Evaluación", "## 🌐 Glosario bilingüe",
                        "## 📗 Referencias verificables",
                        "## 🧯 Riesgos jurídicos, éticos, comerciales y reputacionales"):
            assert seccion in texto, "{} sin «{}»".format(archivo.name, seccion)
        assert len(c["casos"]) >= 3 and len(c["ejercicios"]) >= 6 and len(c["preguntas"]) >= 5
        etiquetas = {r[0] for r in c["riesgos"]}
        assert {"Jurídico", "Ético", "Comercial", "Reputacional"} <= etiquetas <= {
            "Jurídico", "Ético", "Comercial", "Reputacional", "Financiero"}
        assert 3 <= len(c["refs"]) <= 6, c["n"]
        assert len(c["glosario"]) >= 6, c["n"]


def test_el_codigo_de_cada_clase_se_ejecuta():
    for c in CLASES:
        cod = c["codigo"]
        assert cod["lenguaje"] == "python"
        exec(compile(cod["fuente"], "clase-" + c["n"], "exec"), {"__name__": "__clase__"})


def test_las_clases_financieras_remiten_a_los_programas_hermanos():
    for n in ("10", "11"):
        c = next(x for x in CLASES if x["n"] == n)
        texto = " ".join(a for a, _ in c["programas_hermanos"])
        assert "finance-and-banking-evolution-program" in texto, n


def test_cada_obra_citada_existe_y_tiene_idea_anclada():
    from spec.aportes import APORTES
    for c in CLASES:
        for clave, ident in c["refs"]:
            assert clave in bibliografia.LIBROS, clave
            assert ident in APORTES[clave], (clave, ident)


def test_laboratorios_y_casos():
    for lab in LABS:
        archivo = SALIDA / "labs" / "lab-{}-{}.md".format(lab["n"], lab["slug"])
        assert palabras(archivo) >= 600, archivo.name
    for s in CASOS:
        archivo = SALIDA / "cases" / "caso-{}-{}.md".format(s["n"], s["slug"])
        assert palabras(archivo) >= 600, archivo.name
        assert len(s["decisiones"]) == 3
        for d in s["decisiones"]:
            assert len(d["opciones"]) >= 3 and d["mejor"]
        assert s["hechos"] and s["incertidumbres"] and s["criterio"]
        if s.get("real"):
            assert s["fuente"].startswith("http") or s["fuente"], s["slug"]


def test_las_diez_practicas_pedidas_tienen_laboratorio():
    titulos = " ".join(l["titulo"].lower() for l in LABS)
    for clave in ("agente comercial", "comisiones", "rentabilidad", "crm", "proveedores", "bancarios",
                  "consultiva financiera", "internacional", "tecnológica", "conflicto de interés"):
        assert clave in titulos, clave


def test_las_veinte_profesiones_pedidas_estan_cubiertas():
    cuerpo = (SALIDA / "clase-01-mapa-de-profesiones-comerciales-de-intermediacion.md").read_text(encoding="utf-8").lower()
    for profesion in ("agente comercial", "representante comercial", "comisionista", "intermediario comercial",
                      "distribuidor", "mayorista", "corredor de productos", "agente de compras",
                      "ejecutivo comercial", "account executive", "key account manager",
                      "business development manager", "representante de fabricantes",
                      "agente de comercio internacional", "consultor comercial", "agente de ventas independiente",
                      "ejecutivo de productos bancarios", "comercializador de seguros",
                      "distribución de productos financieros", "alianzas"):
        assert profesion in cuerpo, profesion


def test_las_ocho_ampliaciones_existen_en_sus_clases():
    assert {a["eje"] for v in AMPLIACIONES_INTERMEDIACION.values() for a in v} == {"V", "W", "X", "Y", "Z", "AA", "AB", "AC"}
    for ref in AMPLIACIONES_INTERMEDIACION:
        parte, n = ref.split(".")
        archivo = next((ROOT / "curriculum").glob("part-{}-*/class-{}-*.md".format(parte, n)))
        texto = archivo.read_text(encoding="utf-8")
        assert "### Eje " in texto and ESPECIALIZACION["slug"] in texto, archivo.name


def test_toda_norma_nombrada_enlaza_su_texto_oficial():
    for archivo in list(SALIDA.rglob("*.md")):
        texto = archivo.read_text(encoding="utf-8")
        for clave, datos in normas.NORMAS.items():
            if datos["numero"] in texto:
                assert normas.url(clave) in texto, (archivo.name, datos["numero"])


def test_entregables_existen_y_estan_enlazados():
    plantillas = ("agente-comercial-plan.md", "contrato-agencia-checklist.md", "comisiones-reglas.csv",
                  "crm-intermediacion-modelo.csv", "matriz-seleccion-proveedores.csv", "plan-ventas-bancarias.md",
                  "ficha-divulgacion-producto-financiero.md", "registro-conflictos-interes.csv",
                  "plan-representacion-internacional.md", "propuesta-comercial.md")
    readme = (SALIDA / "README.md").read_text(encoding="utf-8")
    for nombre in plantillas:
        assert (ROOT / "templates" / "intermediation" / nombre).exists(), nombre
        assert nombre in readme, nombre
    for nombre in ("assessment.md", "MATRIZ-COMPETENCIAS-INTERMEDIACION", "INTEGRACION-PROGRAMAS-HERMANOS"):
        assert nombre in readme, nombre
    for hermano in ("finance-and-banking-evolution-program", "integral-legal-studies-program",
                    "modern-business-creation-program", "executive-leadership-founder-program",
                    "commerce-operating-system", "lifelong-learning-ecosystem", "state-of-knowledge-observatory"):
        assert hermano in readme, hermano
    assert (SALIDA / "assessment.md").exists()


def test_el_generado_coincide_con_la_especificacion():
    import build_intermediacion as b
    for i, c in enumerate(CLASES):
        esperado = b.render_clase(i).rstrip("\n") + "\n"
        real = (SALIDA / b.nombre_clase(c)).read_text(encoding="utf-8")
        assert real == esperado, "Regenerar con tools/build_intermediacion.py: " + c["slug"]
    assert (SALIDA / "README.md").read_text(encoding="utf-8") == b.render_readme().rstrip("\n") + "\n"
    for i, s in enumerate(CASOS):
        assert (SALIDA / "cases" / b.nombre_caso(s)).read_text(encoding="utf-8") == \
            b.render_caso(i).rstrip("\n") + "\n"
    for i, l in enumerate(LABS):
        assert (SALIDA / "labs" / b.nombre_lab(l)).read_text(encoding="utf-8") == \
            b.render_lab(i).rstrip("\n") + "\n"


def test_reglas_de_comisiones_se_pueden_cargar():
    filas = list(csv.DictReader((ROOT / "templates/intermediation/comisiones-reglas.csv").open(encoding="utf-8")))
    assert len(filas) >= 6


def test_no_hay_marcadores_pendientes():
    patron = re.compile(r"TODO|FIXME|lorem ipsum")
    carpetas = [SALIDA, ROOT / "templates" / "intermediation", ROOT / "simulations" / "intermediacion"]
    for carpeta in carpetas:
        for archivo in carpeta.rglob("*"):
            if archivo.is_file() and archivo.suffix in {".md", ".csv", ".py", ".json"}:
                assert not patron.search(archivo.read_text(encoding="utf-8")), archivo.name
