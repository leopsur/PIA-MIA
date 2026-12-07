"""
Ejercicio 64. Encontrar los datos en un DataFrame que no son nulos (NaN).
Explicación: Genera una tabla booleana donde True indica que la celda contiene un dato válido.
"""

import pandas as pd
import numpy as np

df_nulos = pd.DataFrame({'A': [1, np.nan, 3], 'B': [4, 5, np.nan]})
mascara_validos = df_nulos.notna()
print(mascara_validos)
