"""
Ejercicio 57. Reemplazar valores en un DataFrame con la función replace.
Explicación: Busca un valor en toda la tabla y lo sustituye por otro en cualquier columna donde aparezca.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 5, 30]})
df_reemplazado = df_num.replace(5, 50)
print(df_reemplazado)
