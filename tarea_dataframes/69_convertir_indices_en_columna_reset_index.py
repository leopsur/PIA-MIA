"""
Ejercicio 69. Convertir los índices de un DataFrame en una columna con la función reset_index.
Explicación: Devuelve el índice actual como una columna regular dentro del DataFrame y genera un nuevo índice numérico.
"""

import pandas as pd

df_idx = pd.DataFrame({'Edad': [25, 30]}, index=pd.Index(['Ana', 'Luis'], name='Nombre'))
df_con_columna_idx = df_idx.reset_index()
print(df_con_columna_idx)
