def pregunta_01():
    """
    Calcule la suma de los valores de la segunda columna (`value`) del
    archivo `data/data.csv.gz` y retorne el resultado como un número entero.

    Ejemplo del formato de la respuesta:

        214
    """

    raise NotImplementedError
def pregunta_01():
    
    import gzip
    import re

    total = 0
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 2:
                continue
            try:
                total += int(parts[1])
            except ValueError:
                continue  

    return total