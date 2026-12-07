"""
Ejercicio 52. Eliminar filas o registros con la función DataFrame.drop.
Explicación: Permite eliminar múltiples filas a la vez pasando una lista de etiquetas y axis=0.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta', 'Carlos'], 'Edad': [25, 30, 22, 28]})
df_reducido = df.drop([0, 1], axis=0)
print(df_reducido)
