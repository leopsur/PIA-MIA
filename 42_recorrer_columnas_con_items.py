"""
Ejercicio 42. Recorrer cada una de las columnas de un objeto DataFrame con items.
Explicación: Itera columna por columna devolviendo en cada paso el nombre del encabezado y su contenido como Series.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
for nombre_col, serie in df.items():
    print(nombre_col, "->", serie.tolist())
