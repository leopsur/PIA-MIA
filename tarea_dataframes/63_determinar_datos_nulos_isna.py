"""
Ejercicio 63. Determinar los datos en un DataFrame que son nulos (NaN).
Explicación: Genera una tabla booleana del mismo tamaño donde True indica una celda vacía o nula.
"""

import pandas as pd
import numpy as np

df_nulos = pd.DataFrame({'A': [1, np.nan, 3], 'B': [4, 5, np.nan]})
mascara_nulos = df_nulos.isna()
print(mascara_nulos)
