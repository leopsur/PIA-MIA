"""
Ejercicio 41. Agregar una nueva fila a un objeto DataFrame por medio de loc.
Explicación: Añade un registro al final asignando una lista de valores a una nueva etiqueta de índice.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
df.loc[len(df)] = ['Carlos', 28]
print(df)
