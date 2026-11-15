"""
Ejercicio 76. Generar una representación de los elementos de un DataFrame con applymap.
Explicación: Aplica una función celda por celda sobre todo el DataFrame (en Pandas 2.1+ también disponible como df.map()).
"""

import pandas as pd

df_num = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
formateado = df_num.applymap(lambda x: f"{x} pts")
print(formateado)
