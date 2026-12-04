def main():
    """
    Antes de limpiar o analizar un conjunto de datos, un analista debe
    documentar qué problemas tiene. En este laboratorio usted no va a limpiar
    `data/ventas.csv.gz`: va a construir un reporte de calidad que deje evidencia
    de sus problemas, tal como están en el archivo.

    Lea `data/ventas.csv.gz` sin modificar sus valores. Para trabajar con los
    encabezados, normalícelos: páselos a minúsculas, elimine los espacios al
    inicio y al final (y cualquier marca BOM) y reemplace los espacios
    internos por `_`. Las columnas requeridas son `supplier_id`, `supplier`,
    `country`, `city`, `purchase_date`, `amount`, `discount`, `weight`,
    `units`, `unit_price` y `contact_email`.

    Escriba el reporte en `submission/data_quality_report.json` con estas
    claves:

    - `row_count`: cantidad de filas de datos.
    - `column_count`: cantidad de columnas.
    - `missing_required_columns`: lista ordenada de columnas requeridas que no
      están en el archivo.
    - `unexpected_columns`: lista ordenada de columnas del archivo que no son
      requeridas.
    - `duplicate_row_count`: cantidad de filas idénticas a una fila anterior.
    - `duplicate_supplier_id_row_count`: cantidad de filas cuyo `supplier_id`
      aparece más de una vez (cuente todas esas filas, no solo las
      repetidas).
    - `missing_value_count_by_column`: diccionario con la cantidad de valores
      faltantes de cada columna. Considere faltantes las celdas vacías y las
      que contienen `N/A`.
    - `invalid_email_count`: cantidad de valores de `contact_email` que no
      tienen la forma `usuario@dominio.extension`.
    - `invalid_unit_count`: cantidad de valores numéricos de `units` que no son
      enteros positivos. Los valores faltantes no se cuentan aquí.
    - `country_values`: lista ordenada de los valores distintos de `country`,
      escritos exactamente como aparecen en el archivo.

    La función también debe retornar el reporte como un diccionario.

    Ejemplo del formato del reporte:

        {
          "row_count": 103,
          "column_count": 11,
          "missing_required_columns": [],
          ...
          "country_values": [" Colombia ", "CO", ...]
        }
    """

    raise NotImplementedError
def main():
    import json
    import math
    import os
    import re

    import pandas as pd

    requeridas = [
        "supplier_id", "supplier", "country", "city", "purchase_date",
        "amount", "discount", "weight", "units", "unit_price", "contact_email",
    ]

    # Todo como texto, sin convertir vacíos ni "N/A" a NaN: los valores quedan tal cual.
    # utf-8-sig elimina la marca BOM si existe.
    df = pd.read_csv(
        "data/ventas.csv.gz",
        dtype=str,
        keep_default_na=False,
        na_filter=False,
        encoding="utf-8-sig",
    )

    # Normalización de encabezados
    df.columns = [
        re.sub(r"\s+", "_", c.replace("\ufeff", "").strip().lower())
        for c in df.columns
    ]
    columnas = list(df.columns)

    def es_faltante(v):
        v = v.strip()
        return v == "" or v == "N/A"

    # Duplicados exactos (filas idénticas a una anterior)
    duplicate_row_count = int(df.duplicated().sum())

    # Filas con supplier_id repetido (se cuentan todas; se ignoran los faltantes)
    if "supplier_id" in df.columns:
        ids = df["supplier_id"]
        validos = ids[~ids.map(es_faltante)]
        duplicate_supplier_id_row_count = int(validos.duplicated(keep=False).sum())
    else:
        duplicate_supplier_id_row_count = 0

    # Valores faltantes por columna
    missing_value_count_by_column = {
        c: int(df[c].map(es_faltante).sum()) for c in columnas
    }

    # Correos inválidos: todo valor que no tenga la forma usuario@dominio.extension
    if "contact_email" in df.columns:
        patron = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
        invalid_email_count = int(
            sum(1 for v in df["contact_email"] if not patron.fullmatch(v))
        )
    else:
        invalid_email_count = 0

    # Unidades inválidas: valores numéricos que no son enteros positivos
    invalid_unit_count = 0
    if "units" in df.columns:
        for v in df["units"]:
            if es_faltante(v):
                continue
            try:
                n = float(v.strip().replace(",", ""))
            except ValueError:
                continue  # no es numérico
            if math.isnan(n):
                continue
            if not (math.isfinite(n) and n > 0 and n == int(n)):
                invalid_unit_count += 1

    # Valores distintos de country, tal como aparecen (se omiten celdas vacías)
    if "country" in df.columns:
        country_values = sorted({v for v in df["country"] if v != ""})
    else:
        country_values = []

    reporte = {
        "row_count": int(len(df)),
        "column_count": int(len(columnas)),
        "missing_required_columns": sorted(c for c in requeridas if c not in columnas),
        "unexpected_columns": sorted(c for c in columnas if c not in requeridas),
        "duplicate_row_count": duplicate_row_count,
        "duplicate_supplier_id_row_count": duplicate_supplier_id_row_count,
        "missing_value_count_by_column": missing_value_count_by_column,
        "invalid_email_count": invalid_email_count,
        "invalid_unit_count": invalid_unit_count,
        "country_values": country_values,
    }

    os.makedirs("submission", exist_ok=True)
    with open("submission/data_quality_report.json", "w", encoding="utf-8") as f:
        json.dump(reporte, f, ensure_ascii=False, indent=2)

    return reporte