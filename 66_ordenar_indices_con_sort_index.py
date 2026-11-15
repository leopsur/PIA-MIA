"""
Ejercicio 66. Ordenar los índices de un DataFrame con la función sort_index.
Explicación: Reorganiza las filas siguiendo el orden ascendente o descendente de sus etiquetas de índice.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta']}, index=[2, 0, 1])
df_orden_idx = df.sort_index(ascending=True)
print(df_orden_idx)
