"""
Ejercicio 92. Usar operadores relacionales para comparar elementos de objetos DataFrame.
Explicación: Evalúa condiciones (>, <, ==, !=) celda por celda devolviendo un DataFrame booleano.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
comparacion = df_num >= 15
print(comparacion)
