# -*- coding: utf-8 -*-
"""Normas chilenas que el programa cita, con su texto oficial enlazado.

Estas son las únicas fuentes del programa que cualquiera puede abrir, leer
completas y contrastar sin pagar nada. Por eso se tratan distinto del resto de
la bibliografía: aquí no hay atribución que creer, hay un texto al que ir.

El título de cada norma no está escrito de memoria: es el que devuelve la
propia Biblioteca del Congreso Nacional en su servicio de metadatos
(``nuevo.leychile.cl/servicios/Consulta/obtxml?opt=7&idNorma=...``), consultado
en la fecha de ``CONFIRMADO_EN``. Si alguna vez deja de coincidir, es que la
norma cambió y manda la norma, no este archivo.

Cada entrada declara:

===============  ==========================================================
``numero``       cómo se la nombra en el texto de las clases
``titulo``       título oficial, tal como lo publica BCN
``organismo``    quién la dictó
``id_norma``     identificador de BCN, que es lo que hace resoluble la URL
``url``          texto completo y gratuito
``materia``      para qué se cita dentro del programa
===============  ==========================================================
"""

from __future__ import annotations

# Fecha en que se contrastó cada título contra el servicio de metadatos de BCN.
CONFIRMADO_EN = "2026-09-28"

BASE = "https://www.bcn.cl/leychile/navegar?idNorma={}"

NORMAS = {
    "ley-19496": {
        "numero": "Ley 19.496",
        "titulo": "Establece normas sobre protección de los derechos de los consumidores",
        "organismo": "Ministerio de Economía, Fomento y Reconstrucción",
        "id_norma": "61438",
        "materia": "derechos del consumidor, publicidad engañosa, información y garantías",
    },
    "ley-21719": {
        "numero": "Ley 21.719",
        "titulo": ("Regula la protección y el tratamiento de los datos personales y crea "
                   "la Agencia de Protección de Datos Personales"),
        "organismo": "Ministerio Secretaría General de la Presidencia",
        "id_norma": "1209272",
        "materia": "tratamiento de datos personales, bases de licitud y derechos del titular",
    },
    "ley-19628": {
        "numero": "Ley 19.628",
        "titulo": "Sobre protección de la vida privada",
        "organismo": "Ministerio Secretaría General de la Presidencia",
        "id_norma": "141599",
        "materia": "régimen previo de datos personales, todavía aplicable en lo no derogado",
    },
    "decreto-6-2021": {
        "numero": "Decreto 6/2021",
        "titulo": "Aprueba reglamento de comercio electrónico",
        "organismo": "Ministerio de Economía, Fomento y Turismo",
        "id_norma": "1165504",
        "materia": "obligaciones del proveedor en venta a distancia y comercio electrónico",
    },
    "decreto-52-2024": {
        "numero": "Decreto 52/2024",
        "titulo": ("Aprueba reglamento que regula la forma y condiciones en que los "
                   "proveedores deberán comunicar la exclusión del derecho a retracto y "
                   "los bienes en que excepcionalmente y por su naturaleza procederá tal "
                   "exclusión"),
        "organismo": "Ministerio de Economía, Fomento y Turismo",
        "id_norma": "1206144",
        "materia": "cómo debe comunicarse la exclusión del derecho a retracto",
    },
    "ley-21430": {
        "numero": "Ley 21.430",
        "titulo": "Sobre garantías y protección integral de los derechos de la niñez y adolescencia",
        "organismo": "Ministerio de Desarrollo Social y Familia",
        "id_norma": "1173643",
        "materia": "vida privada, datos personales, dignidad y protección de niños, niñas y adolescentes",
    },
    "ley-17336": {
        "numero": "Ley 17.336",
        "titulo": "Propiedad intelectual",
        "organismo": "Ministerio de Educación Pública",
        "id_norma": "28933",
        "materia": "derechos de autor sobre dibujos, personajes y demás obras originales",
    },
    "codigo-trabajo": {
        "numero": "Código del Trabajo",
        "titulo": "Fija el texto refundido, coordinado y sistematizado del Código del Trabajo",
        "organismo": "Ministerio del Trabajo y Previsión Social",
        "id_norma": "207436",
        "materia": "deber de protección eficaz de la vida y salud de quienes trabajan",
    },
    "decreto-594": {
        "numero": "Decreto 594/1999",
        "titulo": "Aprueba reglamento sobre condiciones sanitarias y ambientales básicas en los lugares de trabajo",
        "organismo": "Ministerio de Salud",
        "id_norma": "167766",
        "materia": "condiciones sanitarias y ambientales y control de riesgos laborales",
    },
    "ley-19733": {
        "numero": "Ley 19.733",
        "titulo": "Sobre libertades de opinión e información y ejercicio del periodismo",
        "organismo": "Ministerio Secretaría General de Gobierno",
        "id_norma": "186049",
        "materia": "libertad de información, derecho de aclaración y rectificación y responsabilidad por abusos",
    },
    "ley-20393": {
        "numero": "Ley 20.393",
        "titulo": "Establece la responsabilidad penal de las personas jurídicas",
        "organismo": "Ministerio Secretaría General de la Presidencia",
        "id_norma": "1008668",
        "materia": "modelo de prevención de delitos y responsabilidad penal de la persona jurídica",
    },
    "codigo-comercio": {
        "numero": "Código de Comercio",
        "titulo": "Código de Comercio",
        "organismo": "Ministerio de Justicia",
        "id_norma": "1974",
        "materia": "mandato comercial, comisión mercantil y actos de comercio",
    },
    "dfl-251": {
        "numero": "DFL 251/1931",
        "titulo": "Compañías de seguros, sociedades anónimas y bolsas de comercio",
        "organismo": "Ministerio de Hacienda",
        "id_norma": "5201",
        "materia": "régimen de las compañías de seguros y de los corredores de seguros",
    },
    "ley-21521": {
        "numero": "Ley 21.521",
        "titulo": "Promueve la competencia e inclusión financiera a través de la innovación y tecnología en la prestación de servicios financieros, Ley Fintec",
        "organismo": "Ministerio de Hacienda",
        "id_norma": "1187323",
        "materia": "servicios financieros tecnológicos, open finance y sistemas alternativos de transacción",
    },
    "ley-18045": {
        "numero": "Ley 18.045",
        "titulo": "Ley de Mercado de Valores",
        "organismo": "Ministerio de Hacienda",
        "id_norma": "29472",
        "materia": "oferta de valores, intermediarios de valores y deberes de información al mercado",
    },
    "ley-20009": {
        "numero": "Ley 20.009",
        "titulo": "Establece un régimen de limitación de responsabilidad para titulares o usuarios de tarjetas de pago y transacciones electrónicas en caso de extravío, hurto, robo o fraude",
        "organismo": "Ministerio de Hacienda",
        "id_norma": "236736",
        "materia": "limitación de responsabilidad del titular ante fraudes con tarjetas y transacciones electrónicas",
    },
}


def url(clave):
    """Texto completo y gratuito de la norma en Ley Chile."""
    return BASE.format(NORMAS[clave]["id_norma"])


def enlace(clave):
    """La norma citada como se debe citar: nombre enlazado a su texto."""
    return "[{}]({})".format(NORMAS[clave]["numero"], url(clave))


def cita(clave):
    """Nombre, título oficial y enlace, para cuando hace falta el detalle."""
    n = NORMAS[clave]
    return "{} — *{}* ({})".format(enlace(clave), n["titulo"], n["organismo"])
