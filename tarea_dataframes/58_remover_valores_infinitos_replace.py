"""
Ejercicio 58. Remover valores infinitos (-np.inf y np.inf) de un DataFrame con replace.
Explicación: Limpia errores matemáticos de división por cero convirtiendo los infinitos en NaN para poder tratarlos.
"""

import pandas as pd
import numpy as np

df_inf = pd.DataFrame({'x': [1.0, np.inf, -np.inf, 4.5]})
df_limpio = df_inf.replace([np.inf, -np.inf], np.nan)
print(df_limpio)
