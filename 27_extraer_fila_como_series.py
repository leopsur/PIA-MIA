"""
Ejercicio 27. Extraer una fila de un DataFrame como un objeto Series.
Explicación: Recupera todos los valores de una fila específica indexados por el nombre de sus columnas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
fila_0 = df.loc[0]
print(fila_0)
print("Tipo:", type(fila_0))
