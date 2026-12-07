"""
Ejercicio 65. Reemplazar los NaN (nulo) con un valor específico usando la función fillna.
Explicación: Rellena todas las celdas vacías con un valor constante, una media o un diccionario por columna.
"""

import pandas as pd
import numpy as np

df_nulos = pd.DataFrame({'A': [1, np.nan, 3], 'B': [4, 5, np.nan]})
df_relleno = df_nulos.fillna(0)
print(df_relleno)
