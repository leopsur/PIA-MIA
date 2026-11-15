"""
Ejercicio 54. Combinar dos objetos DataFrame con la función merge.
Explicación: Realiza cruces relacionales estilo SQL (inner, left, right, outer) mediante una o más columnas clave.
"""

import pandas as pd

df_a = pd.DataFrame({'id': [1, 2], 'nombre': ['Ana', 'Luis']})
df_b = pd.DataFrame({'id': [1, 2], 'sueldo': [2000, 2500]})
combinado = pd.merge(df_a, df_b, on='id', how='inner')
print(combinado)
