"""
Ejercicio 28. Cambiar el orden de dos columnas de un objeto DataFrame.
Explicación: Reorganiza la posición visual y estructural de las columnas pasando una lista con el orden deseado.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
df = df[['Edad', 'Nombre', 'Nota']]
print(df)
