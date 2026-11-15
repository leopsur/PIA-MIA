"""
Ejercicio 84. Calcular el promedio y la mediana por cada fila y columna con mean y median.
Explicación: Obtiene las medidas de tendencia central a nivel vertical (columnas) u horizontal (filas).
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
print("Promedio por columna:\n", df_num.mean(axis=0))
print("Mediana por fila:\n", df_num.median(axis=1))
