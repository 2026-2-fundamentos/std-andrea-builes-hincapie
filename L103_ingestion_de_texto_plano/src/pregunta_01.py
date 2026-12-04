def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """

    raise NotImplementedError
def pregunta_01():
    import re
    import pandas as pd

    # Una fila de clúster empieza con: número, cantidad, porcentaje con coma y "%"
    patron = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+(?:,\d+)?)\s*%\s*(.*)$")

    registros = []
    actual = None

    with open("data/clusters_report.txt", encoding="utf-8") as f:
        for linea in f:
            linea = linea.rstrip("\n")
            m = patron.match(linea)
            if m:
                # Cierra el clúster anterior y abre uno nuevo
                if actual is not None:
                    registros.append(actual)
                actual = {
                    "cluster": int(m.group(1)),
                    "cantidad_de_palabras_clave": int(m.group(2)),
                    "porcentaje_de_palabras_clave": float(m.group(3).replace(",", ".")),
                    "texto": m.group(4).strip(),
                }
            elif actual is not None and linea.strip():
                # Línea de continuación de las palabras clave
                actual["texto"] += " " + linea.strip()
            # Las líneas de encabezado (antes del primer clúster) se ignoran

    if actual is not None:
        registros.append(actual)

    filas = []
    for r in registros:
        texto = re.sub(r"\s+", " ", r["texto"]).strip().rstrip(".")
        palabras = [p.strip() for p in texto.split(",") if p.strip()]
        filas.append(
            {
                "cluster": r["cluster"],
                "cantidad_de_palabras_clave": r["cantidad_de_palabras_clave"],
                "porcentaje_de_palabras_clave": r["porcentaje_de_palabras_clave"],
                "principales_palabras_clave": ", ".join(palabras),
            }
        )

    return pd.DataFrame(
        filas,
        columns=[
            "cluster",
            "cantidad_de_palabras_clave",
            "porcentaje_de_palabras_clave",
            "principales_palabras_clave",
        ],
    )