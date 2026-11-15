"""
Ejercicio 53. Combinar dos objetos DataFrame con la función concat.
Explicación: Une tablas apilándolas verticalmente (axis=0) u horizontalmente (axis=1).
"""

import pandas as pd

df1 = pd.DataFrame({'Nombre': ['Ana', 'Luis']})
df2 = pd.DataFrame({'Nombre': ['Marta', 'Carlos']})
df_unido = pd.concat([df1, df2], ignore_index=True)
print(df_unido)
