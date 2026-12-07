"""
Ejercicio 24. Contar el número de columnas que tiene un DataFrame.
Explicación: Devuelve el total de columnas disponibles usando la longitud del índice de columnas o la segunda posición de shape.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
num_columnas = len(df.columns)  # También: df.shape[1]
print("Número de columnas:", num_columnas)
