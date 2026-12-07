"""
Ejercicio 8. Renombrar las columnas de un objeto DataFrame.
Explicación: Sustituye de golpe todos los nombres de las columnas asignando una nueva lista con la misma longitud.
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis'], 'edad': [25, 30], 'nota': [8.5, 7.0]})
df.columns = ['Nombre', 'Edad', 'Calificacion']
print(df)
