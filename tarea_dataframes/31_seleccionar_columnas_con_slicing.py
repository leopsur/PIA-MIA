"""
Ejercicio 31. Seleccionar columnas de un objeto DataFrame usando notación de slicing.
Explicación: Permite elegir rangos contiguos de columnas tanto por nombre (loc) como por posición numérica (iloc).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
rango_cols = df.loc[:, 'Nombre':'Nota']
print(rango_cols)
