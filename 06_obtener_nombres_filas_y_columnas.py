"""
Ejercicio 6. Obtener los nombres de las filas y las columnas de un DataFrame.
Explicación: Devuelve los objetos de índice que identifican las etiquetas de filas (index) y los encabezados de columnas (columns).
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis'], 'edad': [25, 30]})
filas = df.index
columnas = df.columns
print("Filas:", filas)
print("Columnas:", columnas)
