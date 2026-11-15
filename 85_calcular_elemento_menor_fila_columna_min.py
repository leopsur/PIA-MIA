"""
Ejercicio 85. Calcular el elemento menor por cada fila y columna con la función min.
Explicación: Encuentra el valor mínimo de cada columna (axis=0) o de cada fila (axis=1).
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
print("Mínimo por columna:\n", df_num.min(axis=0))
print("Mínimo por fila:\n", df_num.min(axis=1))
