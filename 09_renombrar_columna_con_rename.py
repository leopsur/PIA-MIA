"""
Ejercicio 9. Renombrar una columna de un DataFrame con la función rename.
Explicación: Permite cambiar el nombre de una o varias columnas concretas mediante un diccionario sin alterar las demás.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Calificacion': [8.5, 7.0]})
df = df.rename(columns={'Calificacion': 'Nota'})
print(df)
