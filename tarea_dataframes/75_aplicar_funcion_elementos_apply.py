"""
Ejercicio 75. Aplicar una función a todos los elementos de un DataFrame con la función apply.
Explicación: Ejecuta una función personalizada o de NumPy a lo largo de cada columna (axis=0) o fila (axis=1).
"""

import pandas as pd

df_num = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
doble = df_num.apply(lambda x: x * 2)
print(doble)
