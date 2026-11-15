"""
Ejercicio 29. Crea un DataFrame a partir de uno existente tomando alguna de las columnas del DataFrame existente.
Explicación: Genera una tabla independiente con un subconjunto de columnas seleccionadas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
df_sub = df[['Nombre', 'Nota']].copy()
print(df_sub)
