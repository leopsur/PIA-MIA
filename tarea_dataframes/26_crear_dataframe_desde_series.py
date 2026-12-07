"""
Ejercicio 26. Crear un objeto DataFrame a partir de objetos Series.
Explicación: Combina múltiples objetos Series unidimensionales como columnas dentro de un nuevo DataFrame.
"""

import pandas as pd

s1 = pd.Series([10, 20, 30])
s2 = pd.Series(['A', 'B', 'C'])
df_series = pd.DataFrame({'Numeros': s1, 'Letras': s2})
print(df_series)
