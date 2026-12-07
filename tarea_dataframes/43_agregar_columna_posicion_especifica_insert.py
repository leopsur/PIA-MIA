"""
Ejercicio 43. Agregar una columna en una posición específica con la función DataFrame.insert.
Explicación: Permite definir explícitamente los parámetros loc, column y value para insertar una columna en cualquier lugar.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
df.insert(loc=0, column='ID', value=[101, 102, 103])
print(df)
