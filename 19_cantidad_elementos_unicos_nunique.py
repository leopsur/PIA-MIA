"""
Ejercicio 19. Encontrar la cantidad de elementos únicos por cada fila y columna con nunique.
Explicación: Cuenta cuántos valores distintos existen por columna (axis=0) o por fila (axis=1).
"""

import pandas as pd

df = pd.DataFrame({'A': [1, 1, 2], 'B': [1, 3, 2]})
print("Únicos por columna:\n", df.nunique(axis=0))
print("Únicos por fila:\n", df.nunique(axis=1))
