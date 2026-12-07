"""
Ejercicio 62. Contar los elementos que son nulos (NaN) en un objeto DataFrame.
Explicación: Calcula cuántos valores faltantes hay por columna (.sum()) o en toda la tabla (.sum().sum()).
"""

import pandas as pd
import numpy as np

df_nulos = pd.DataFrame({'A': [1, np.nan, 3], 'B': [np.nan, 5, np.nan]})
print("Nulos por columna:\n", df_nulos.isna().sum())
print("Total nulos:", df_nulos.isna().sum().sum())
