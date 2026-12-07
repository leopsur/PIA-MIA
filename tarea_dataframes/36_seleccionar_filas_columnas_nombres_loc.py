"""
Ejercicio 36. Seleccionar filas y columnas a partir de sus nombres con loc.
Explicación: Accede a subconjuntos de datos utilizando las etiquetas explícitas del índice y los nombres de columnas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22], 'Nota': [8.5, 7.0, 9.2]})
sub_etiquetas = df.loc[0:1, ['Nombre', 'Nota']]
print(sub_etiquetas)
