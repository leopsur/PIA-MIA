"""
Ejercicio 83. Calcular el elemento mayor por cada fila y columna con la función max.
Explicación: Encuentra el valor máximo de cada columna (axis=0) o de cada fila (axis=1).
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
print("Máximo por columna:\n", df_num.max(axis=0))
print("Máximo por fila:\n", df_num.max(axis=1))
