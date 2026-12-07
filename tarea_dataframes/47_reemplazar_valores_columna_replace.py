"""
Ejercicio 47. Reemplazar valores de una columna por medio de la función replace.
Explicación: Sustituye valores específicos dentro de una columna por otros nuevos usando un diccionario de mapeo.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['Sevilla', 'Madrid', 'Valencia']})
df['Ciudad'] = df['Ciudad'].replace({'Sevilla': 'SEV', 'Madrid': 'MAD'})
print(df)
