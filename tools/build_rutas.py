# -*- coding: utf-8 -*-
"""Generador de las rutas profesionales por rol.

Lee `curriculum/spec/roles.py` y escribe una página por rol en `rutas/`, más el
índice `rutas/README.md`. Cada página describe el puesto, el día a día, las
competencias, el recorrido concreto dentro del programa, los artefactos que lo
acreditan, la progresión de carrera y los mitos habituales.

Uso:
    python tools/build_rutas.py
"""

from __future__ import annotations

import importlib
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "curriculum"))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from spec.partes import PARTES, por_numero  # noqa: E402
from spec.roles import FAMILIAS, ROLES  # noqa: E402
from spec.roles_c import ESPECIALIZACION  # noqa: E402

FECHA = "2026-10-13"
SALIDA = os.path.join(RAIZ, "rutas")

_CACHE_CLASES = {}


def clases_de(num):
    if num not in _CACHE_CLASES:
        _CACHE_CLASES[num] = importlib.import_module("spec.clases_p{}".format(num)).CLASES
    return _CACHE_CLASES[num]


def clase(num_parte, n):
    for c in clases_de(num_parte):
        if c["n"] == n:
            return c
    raise KeyError("Clase {}.{} inexistente".format(num_parte, n))


def escribir(ruta, contenido):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(contenido.rstrip() + "\n")


def enlace_parte(num):
    p = por_numero(num)
    return "[**Parte {} — {}**](../curriculum/{}/README.md)".format(num, p["titulo"], p["slug"])


def enlace_clase(num_parte, n):
    p = por_numero(num_parte)
    c = clase(num_parte, n)
    return "[{}.{} · {}](../curriculum/{}/class-{}-{}.md)".format(
        num_parte, n, c["titulo"], p["slug"], n, c["slug"])


def render_rol(rol):
    p = []
    a = p.append

    a("# {} {}".format(rol["emoji"], rol["titulo"]))
    a("")
    a("> {}".format(rol["resumen"]))
    a(">")
    a("> **Nivel de entrada:** {} · **Foco:** {} · **Señal de mercado:** {}".format(
        rol["nivel"], rol["foco"], rol["credencial"]))
    a("")

    a("## 🧭 Qué es y por qué importa")
    a("")
    for parrafo in rol["que_es"]:
        a(parrafo)
        a("")

    a("## 🗓️ Un día en el puesto")
    a("")
    for item in rol["dia"]:
        a("- {}".format(item))
    a("")

    a("## 🧠 Qué necesitas saber")
    a("")
    a("### Conocimiento del oficio")
    a("")
    for item in rol["tecnico"]:
        a("- {}".format(item))
    a("")
    a("### Herramientas")
    a("")
    a("```text")
    a(rol["herramientas"])
    a("```")
    a("")
    a("La herramienta no hace al profesional. Lo que el mercado paga es el **criterio** para decidir qué "
      "medir, qué descartar y qué recomendar cuando la evidencia es incompleta.")
    a("")
    a("### Habilidades no técnicas")
    a("")
    for item in rol["blandas"]:
        a("- {}".format(item))
    a("")

    a("## 📚 Tu ruta en el programa")
    a("")
    a("Orden recomendado. Todas las rutas asumen que empiezas por la "
      "[parte 01](../curriculum/part-01-marketing-y-ventas-fundamentos-del-sistema-comercial/README.md), "
      "que entrega el mapa del sistema comercial completo.")
    a("")
    for i, (num, por_que) in enumerate(rol["ruta"], start=1):
        a("{}. 📚 {} · {}".format(i, enlace_parte(num), por_que))
    a("")
    a("### Clases por las que empezar")
    a("")
    for num_parte, n, por_que in rol["clases"]:
        a("- 🎯 {} — {}".format(enlace_clase(num_parte, n), por_que))
    a("")
    if rol.get("espec_clases"):
        base = "../curriculum/specializations/{}".format(ESPECIALIZACION["slug"])
        a("### Especialización: {}".format(ESPECIALIZACION["titulo"]))
        a("")
        a("Este rol se apoya en la [especialización transversal]({}/README.md) "
          "`{}` (clases 01–12 y laboratorios 01–10). Para tu puesto, recorre estas clases y laboratorios "
          "después de las partes base:".format(base, ESPECIALIZACION["slug"]))
        a("")
        for n, por_que in rol["espec_clases"]:
            slug, titulo = ESPECIALIZACION["clases"][n]
            a("- 🎯 [Clase {} · {}]({}/clase-{}-{}.md) — {}".format(n, titulo, base, n, slug, por_que))
        for n, por_que in rol.get("espec_labs", []):
            a("- 🧪 Laboratorio {} · {} — {} ([`labs/`]({}/labs/))".format(
                n, ESPECIALIZACION["labs"][n], por_que, base))
        a("")
        a("Los casos de esa especialización usan datos sintéticos de Ruta Andina SpA y se rotulan como tales. "
          "La teoría financiera, jurídica y empresarial profunda se remite a los programas hermanos; esta ruta "
          "enseña el oficio comercial y no habilita para actividades reguladas.")
        a("")

    a("## 🧪 Práctica y evaluación")
    a("")
    a("| Recurso | Ruta |")
    a("|---|---|")
    for num in rol["labs"]:
        pt = por_numero(num)
        a("| 🧪 Laboratorios de la parte {} — {} | [`labs/part-{}/`](../labs/part-{}/) |".format(
            num, pt["titulo"], num, num))
    for num in rol["labs"][:2]:
        a("| ✅ Evaluación de la parte {} | [`assessments/part-{}-assessment.md`](../assessments/part-{}-assessment.md) |".format(
            num, num, num))
    a("| 📋 Rúbricas y criterios | [`docs/EVALUACION-Y-RUBRICAS.md`](../docs/EVALUACION-Y-RUBRICAS.md) |")
    a("| 📂 Estándar de evidencia | [`docs/ESTANDAR-DE-EVIDENCIA.md`](../docs/ESTANDAR-DE-EVIDENCIA.md) |")
    a("")

    a("## 📥 Artefactos que acreditan este rol")
    a("")
    a("Estos son los entregables que conviene llevar a una postulación. No describen responsabilidades: "
      "muestran trabajo que alguien puede auditar.")
    a("")
    for art in rol["artefactos"]:
        a("- [ ] {}".format(art))
    a("")

    a("## 🎓 Credenciales y señales de mercado")
    a("")
    for cred in rol["credenciales"]:
        a("- {}".format(cred))
    a("")

    a("## 📈 Progresión de carrera y rangos")
    a("")
    a(rol["progresion"])
    a("")
    a("Rangos **orientativos y aproximados**. Varían mucho por sector, tamaño de empresa, industria y "
      "experiencia; son referencia de mercado, no promesa:")
    a("")
    a("```text")
    a(rol["salario"])
    a("```")
    a("")

    a("## ⚠️ Mitos y errores comunes")
    a("")
    a("| Mito | Realidad |")
    a("|---|---|")
    for mito, realidad in rol["mitos"]:
        a("| {} | {} |".format(mito, realidad))
    a("")

    a("## ⚖️ Nota de honestidad")
    a("")
    a(rol["honestidad"])
    a("")
    a("> El programa **no certifica ni garantiza empleo**. Acredita evidencia de trabajo: los artefactos son "
      "la credencial y deben poder defenderse ante preguntas técnicas.")
    a("")

    a("---")
    a("")
    a("[⬅ Todas las rutas](README.md) · [Currículo](../curriculum/README.md) · "
      "[Ruta de aprendizaje](../docs/RUTA-DE-APRENDIZAJE.md) · [Programa](../README.md)")
    return "\n".join(p)


def render_indice():
    p = []
    a = p.append

    a("# 🧭 Rutas profesionales por rol")
    a("")
    a("El programa tiene **336 clases**; no todas son para todos a la vez. Estas {} rutas ordenan el "
      "recorrido según el puesto al que apuntas: qué partes hacer, en qué orden, con qué laboratorios "
      "practicar y qué artefactos llevar a una postulación.".format(len(ROLES)))
    a("")
    a("> Cada ruta asume que empiezas por la "
      "[parte 01](../curriculum/part-01-marketing-y-ventas-fundamentos-del-sistema-comercial/README.md): "
      "el mapa del sistema comercial es el cimiento común de todos los roles.")
    a("")
    a("## Elegir en un minuto")
    a("")
    a("| Si te interesa… | Mira esta ruta |")
    a("|---|---|")
    a("| Que los números signifiquen lo que dicen | [{} Analista de marketing]({}.md) |".format("📊", "analista-de-marketing"))
    a("| Decidir dónde compite la empresa | [{} Marketing manager]({}.md) |".format("🎯", "marketing-manager"))
    a("| Traducir producto en oferta que se vende | [{} Product marketing]({}.md) |".format("🧩", "product-marketing"))
    a("| Experimentar sobre todo el recorrido | [{} Growth manager]({}.md) |".format("🚀", "growth-manager"))
    a("| Abrir conversaciones desde cero | [{} SDR / BDR]({}.md) |".format("📞", "sdr-bdr"))
    a("| Responder por un número de cierre | [{} Ejecutivo comercial]({}.md) |".format("🤝", "ejecutivo-comercial"))
    a("| Que el cliente obtenga lo que compró | [{} Customer Success]({}.md) |".format("🔁", "customer-success"))
    a("| Que las tres áreas usen la misma cifra | [{} RevOps]({}.md) |".format("⚙️", "revops"))
    a("| Invertir en medios y responder por ello | [{} Performance marketer]({}.md) |".format("📈", "performance-marketer"))
    a("| Escribir lo que informa y convierte | [{} Content manager]({}.md) |".format("✍️", "content-manager"))
    a("| Operar una tienda que deje margen | [{} E-commerce manager]({}.md) |".format("🛒", "ecommerce-manager"))
    a("| Que el mercado te recuerde | [{} Brand manager]({}.md) |".format("🎨", "brand-manager"))
    a("| Decidir cómo llega la oferta al mercado | [{} Head of GTM]({}.md) |".format("🗺️", "head-of-gtm"))
    a("| Dirigir marketing ante un directorio | [{} CMO]({}.md) |".format("🏛️", "cmo"))
    a("| Dirigir un equipo comercial | [{} VP de ventas]({}.md) |".format("🏅", "vp-sales"))
    a("| Dirigir el motor de ingresos completo | [{} CRO]({}.md) |".format("👑", "cro"))
    a("| Vender lo que estás construyendo | [{} Founder]({}.md) |".format("🚩", "founder"))
    a("| Vender por cuenta de otros y vivir de comisiones | [{} Agente comercial independiente]({}.md) |".format("🪪", "agente-comercial-independiente"))
    a("| Comprar, almacenar y revender con margen | [{} Distribuidor y mayorista]({}.md) |".format("📦", "distribuidor-y-mayorista"))
    a("| Representar o abrir mercados entre países | [{} Comercio internacional]({}.md) |".format("🌎", "comercio-internacional"))
    a("| Comunicar con claridad productos financieros y bancarios | [{} Productos financieros y bancarios]({}.md) |".format("🏦", "productos-financieros-y-bancarios"))
    a("| Construir canales y socios que vendan contigo | [{} Alianzas y partnerships]({}.md) |".format("🔗", "alianzas-y-partnerships"))
    a("")

    for familia in FAMILIAS:
        roles = [r for r in ROLES if r["familia"] == familia]
        if not roles:
            continue
        a("## {}".format(familia))
        a("")
        for rol in roles:
            a("### {} [{}]({}.md)".format(rol["emoji"], rol["titulo"], rol["slug"]))
            a("")
            a(rol["resumen"])
            a("")
            a("**Nivel:** {} · **Foco:** {}".format(rol["nivel"], rol["foco"]))
            a("")
            partes = ", ".join(n for n, _ in rol["ruta"])
            a("📚 Partes: {} · 🧪 Labs: {} · 📖 **[Guía completa del rol →]({}.md)**".format(
                partes, ", ".join(rol["labs"]), rol["slug"]))
            a("")

    a("## Cobertura del programa por rol")
    a("")
    a("| Rol | Familia | Partes principales | Artefacto faro |")
    a("|---|---|---|---|")
    for rol in ROLES:
        partes = ", ".join(n for n, _ in rol["ruta"][:4])
        a("| {} [{}]({}.md) | {} | {} | {} |".format(
            rol["emoji"], rol["titulo"], rol["slug"], rol["familia"], partes, rol["artefactos"][0]))
    a("")

    a("## Variantes profesionales cubiertas sin duplicar rutas")
    a("")
    a("Estas variantes combinan una ruta existente con clases de especialización. Se creará una ruta nueva "
      "sólo si una evaluación futura demuestra que esta combinación no cubre el trabajo real.")
    a("")
    a("| Variante | Ruta base | Especialización | Evidencia faro |")
    a("|---|---|---|---|")
    variantes = [
        ("Product Manager / Product Owner / dirección de producto", "product-marketing", "05.11, 19.09 y 05.13", "product brief, roadmap de resultados y backlog gobernado"),
        ("Investigación de mercados", "analista-de-marketing", "02.04, 03.03–07 y 03.12", "plan, guion, libro de códigos e informe trazable"),
        ("Customer Experience Manager", "customer-success", "02.07, 18.01, 18.06 y 18.14", "journey, recuperación de servicio y sistema VoC"),
        ("Key Account Manager / venta consultiva", "ejecutivo-comercial", "09.07–14, 16.07 y 18.10–11", "mapa de cuenta, plan mutuo y renovación rentable"),
        ("Especialista CRM", "revops", "16.01–14 y 17.08–14", "modelo de datos, gobierno y observabilidad"),
        ("Consultor de negocios", "founder", "03.10, 05.11, 07.14 y 23.14", "diagnóstico, business case y sistema de gestión"),
        ("Account Executive, Key Account Manager y Business Development Manager (intermediación y cuentas clave)", "ejecutivo-comercial", "09.09–14, 22.06–08 y especialización de intermediación (clases 01, 02, 08 y 12)", "mapa de cuentas, plan comercial por cuenta y propuesta con alcance y exclusiones"),
        ("Consultor comercial independiente", "agente-comercial-independiente", "08.08, 10.03 y especialización de intermediación (clases 03, 06, 07 y 08)", "propuesta de servicio, contrato anotado y análisis de rentabilidad"),
        ("Reputación, relaciones públicas y comunicación corporativa", "brand-manager", "06.10, 06.11, 23.13 y especialización de reputación (clases 01–10)", "plan de gestión reputacional y protocolo de crisis aprobado"),
        ("Community y social listening manager", "content-manager", "03.11, 12.07–08 y especialización de reputación (clases 05, 09 y 10)", "sistema de escucha con umbrales y bitácora de verificación"),
        ("Vocería y marca personal ejecutiva", "founder", "06.11 y especialización de reputación (clases 02, 06 y 08)", "manual de marca personal y guía de vocería ensayada"),
    ]
    for variante, base, especializacion, evidencia in variantes:
        rol = next(r for r in ROLES if r["slug"] == base)
        a("| **{}** | [{}]({}.md) | {} | {} |".format(
            variante, rol["titulo"], base, especializacion, evidencia))
    a("")

    a("La especialización transversal "
      "[Reputación, relaciones públicas y comunicación de crisis]"
      "(../curriculum/specializations/reputacion-relaciones-publicas-y-crisis/README.md) trae ocho rutas por rol "
      "y cinco niveles de dominio propios, con sus plantillas en "
      "[templates/reputation](../templates/reputation/plan-gestion-reputacional.md).")
    a("")

    a("La especialización transversal "
      "[Intermediación comercial, representación y venta especializada]"
      "(../curriculum/specializations/{}/README.md) (12 clases y 10 laboratorios) sostiene las "
      "cinco rutas de la familia *Intermediación y canales* y las variantes anteriores.".format(
          ESPECIALIZACION["slug"]))
    a("")

    a("## Cómo usar una ruta")
    a("")
    a("1. **Lee la guía completa del rol** antes de empezar: describe el día a día real, no una lista de "
      "temas.")
    a("2. **Sigue el orden de partes** indicado; cada una supone la anterior.")
    a("3. **Produce los artefactos** de la sección de portafolio. Son la credencial.")
    a("4. **Aprueba las evaluaciones** de las partes de tu ruta con 80/100 o más.")
    a("5. **Documenta cada artefacto** con problema, método, decisiones tomadas y descartadas.")
    a("")
    a("> Seis artefactos documentados muestran más competencia que veinte incompletos.")
    a("")
    a("---")
    a("")
    a("[⬅ Programa](../README.md) · [Currículo](../curriculum/README.md) · "
      "[Ruta de aprendizaje](../docs/RUTA-DE-APRENDIZAJE.md) · "
      "[Mapa de competencias](../docs/MAPA-DE-COMPETENCIAS.md)")
    return "\n".join(p)


def main():
    os.makedirs(SALIDA, exist_ok=True)
    esperados = {"README.md"} | {"{}.md".format(r["slug"]) for r in ROLES}
    for existente in os.listdir(SALIDA):
        if existente.endswith(".md") and existente not in esperados:
            os.remove(os.path.join(SALIDA, existente))
            print("Eliminado obsoleto: rutas/{}".format(existente))

    for rol in ROLES:
        escribir(os.path.join(SALIDA, "{}.md".format(rol["slug"])), render_rol(rol))
    escribir(os.path.join(SALIDA, "README.md"), render_indice())

    print("Rutas generadas: {} roles + índice".format(len(ROLES)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
