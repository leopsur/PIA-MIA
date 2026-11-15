"""
Ejercicio 30. Seleccionar todas las columnas de un DataFrame, excepto una en particular.
Explicación: Excluye una columna concreta sin tener que escribir manualmente el resto de encabezados.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
sin_edad = df.loc[:, df.columns != 'Edad']
print(sin_edad)
