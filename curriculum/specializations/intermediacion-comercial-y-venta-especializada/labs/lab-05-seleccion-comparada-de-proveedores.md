# Laboratorio 05 — Selección comparada de proveedores

[⬅ Anterior](lab-04-crm-de-intermediacion-comercial.md) · [Especialización](../README.md) · [Siguiente ➡](lab-06-plan-de-ventas-de-productos-bancarios.md)

## 🎯 Objetivo

Comparar tres proveedores con criterios ponderados y sensibilidad, de modo que la recomendación al cliente dependa de su necesidad y no de la comisión que paga cada proveedor, y que esa comisión se declare.

## 📌 Contexto

Quien intermedia entre proveedores y compradores tiene un incentivo permanente a recomendar al que paga mejor. El laboratorio separa el criterio del cliente del interés económico del intermediario con un procedimiento verificable: pesos fijados por el cliente, puntajes con evidencia, comisión declarada y sensibilidad. El resultado es una recomendación que se puede defender frente a un reclamo.

## 🧰 Insumos

- La [matriz de selección de proveedores](../../../../templates/intermediation/matriz-seleccion-proveedores.csv) con criterios, pesos, puntajes y comisión.
- El módulo [proveedores.py](../../../../simulations/intermediacion/proveedores.py), que calcula puntajes, análisis de sensibilidad y ranking.
- Los tres proveedores sintéticos del caso y la necesidad del cliente (ver «Datos de práctica»).

## 🪜 Procedimiento

1. Traduce la necesidad del cliente en cinco criterios con pesos que sumen 100 y que fije el cliente, no el proveedor
2. Puntúa a cada proveedor de 1 a 5 en cada criterio con una evidencia por puntaje
3. Calcula el puntaje ponderado y ordena
4. Declara la comisión de cada proveedor sin incluirla como criterio de la recomendación
5. Haz un análisis de sensibilidad moviendo pesos en 10 puntos y registra si el ranking cambia
6. Verifica si el proveedor mejor pagado habría ganado con el criterio del cliente; si no, documenta la recomendación contra el interés económico propio
7. Redacta la recomendación de una página con la comparación y la declaración de la comisión

## 🗂️ Datos de práctica

Necesidad del cliente: transporte de repuestos entre Santiago y regiones. Criterios y pesos: precio 30, calidad 25, plazo 15, soporte 15, cumplimiento 15. Puntajes de 1 a 5: Andes Logística (4, 3, 5, 3, 4) con comisión de 10 %; NorteTech Cargo (3, 5, 4, 4, 5) con comisión de 5 %; Sur Pack (5, 4, 3, 2, 3) con comisión de 12 %. Escenario de sensibilidad: precio 40 y calidad 15. Cada puntaje debe tener una evidencia, por ejemplo una cotización, un contrato modelo o una referencia verificable.

## 📥 Entregable

Matriz comparada con evidencia por puntaje, análisis de sensibilidad, recomendación de una página y declaración de la comisión recibida.

## 📏 Criterios de calidad

- Los pesos los define el cliente y los puntajes citan evidencia, no impresiones.
- La comisión se declara al cliente y no entra en la fórmula de la recomendación.
- La sensibilidad prueba al menos un cambio de pesos y reporta si el ganador cambia.
- La recomendación indica qué no se pudo comparar y qué se debe verificar en el contrato.

### Lectura por niveles de logro

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Los pesos los define el cliente y los puntajes citan evidencia, no impresiones | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La comisión se declara al cliente y no entra en la fórmula de la recomendación | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La sensibilidad prueba al menos un cambio de pesos y reporta si el ganador cambia | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |
| La recomendación indica qué no se pudo comparar y qué se debe verificar en el contrato | se cumple y deja evidencia en el entregable | se declara sin evidencia o no aparece |

## ⏱️ Agenda de trabajo

Reserva unos 150 minutos: 20 para leer el contexto y los datos, 70 para el procedimiento, 35 para redactar el entregable y 25 para contrastarlo con la solución orientadora y registrar qué corregirías.

## 🗝️ Solución orientadora

Con los pesos precio 30, calidad 25, plazo 15, soporte 15 y cumplimiento 15, los puntajes ponderados son 3,75 para Andes Logística, 4,10 para NorteTech y 3,70 para Sur Pack. La comisión que paga cada uno es 10 %, 5 % y 12 %: gana el proveedor que paga la comisión más baja, y la regla correcta es recomendarlo igual, declarando que Sur Pack pagaría más. En la sensibilidad con precio 40 y calidad 15, los puntajes pasan a 3,85, 3,90 y 3,80: NorteTech sigue ganando por poco, y el informe debe decir que la diferencia es pequeña y que otro cliente con otros pesos podría elegir distinto. Si se hubiera incluido la comisión como criterio de 20 %, escalada de 1 a 5 entre 0 y 12 %, Sur Pack habría subido al primer lugar: ese resultado es precisamente la señal del conflicto de interés que el procedimiento evita.

## ⚠️ Errores habituales

- Fijar los pesos después de ver quién paga la comisión más alta.
- Puntuar sin evidencia y con adjetivos.
- No declarar la comisión por temor a perder la confianza del cliente.
- Presentar una diferencia mínima de puntaje como una victoria clara.

## ➕ Extensión

Extensión: repite la comparación con los pesos de otro cliente que priorice plazo sobre precio y describe en un párrafo por qué la misma recomendación no sirve para ambos.

## 🔗 Clases que lo sostienen

[Clase 04](../clase-04-distribucion-consignacion-franquicia-y-licenciamiento.md).
