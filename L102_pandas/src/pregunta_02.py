def pregunta_02():
    """
    ¿Cuántas columnas tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        4
    """

    raise NotImplementedError
def pregunta_02():
   
    with open("data/tbl0.tsv", "r", encoding="utf-8") as f:
        encabezado = f.readline().rstrip("\r\n")

    return len(encabezado.split("\t"))