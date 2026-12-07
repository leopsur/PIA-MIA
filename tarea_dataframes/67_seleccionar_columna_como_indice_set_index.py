"""
Ejercicio 67. Seleccionar una columna de un DataFrame como índice con set_index.
Explicación: Convierte una columna existente en el identificador principal (índice) de las filas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
df_idx = df.set_index('Nombre')
print(df_idx)
