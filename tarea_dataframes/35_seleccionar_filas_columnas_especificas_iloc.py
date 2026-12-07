"""
Ejercicio 35. Seleccionar filas y columnas específicas de un DataFrame con iloc.
Explicación: Filtra simultáneamente coordenadas exactas de filas y columnas usando sus posiciones numéricas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22], 'Nota': [8.5, 7.0, 9.2]})
sub_matriz = df.iloc[[0, 2], [0, 2]]
print(sub_matriz)
