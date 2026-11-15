"""
Ejercicio 89. Calcular el módulo sobre cada elemento de un objeto DataFrame numérico (una matriz).
Explicación: Calcula el resto de la división entera (mod) o el valor absoluto/módulo matemático (abs) celda por celda.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [-5, 15, -25], 'B': [12, -8, 30]})
print("Resto de dividir entre 2 (mod):\n", df_num.mod(2))
print("Módulo matemático / valor absoluto (abs):\n", df_num.abs())
