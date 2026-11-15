"""
Ejercicio 61. Seleccionar los registros que tienen un campo nulo (nan) dentro de una columna.
Explicación: Filtra las filas donde una columna específica tiene datos faltantes usando isna().
"""

import pandas as pd
import numpy as np

df_nulos = pd.DataFrame({'A': [1, np.nan, 3], 'B': [4, 5, np.nan]})
filas_nulas_A = df_nulos[df_nulos['A'].isna()]
print(filas_nulas_A)
