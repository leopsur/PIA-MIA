"""
Ejercicio 77. Reemplazar valores de una columna con la función map de un DataFrame.
Explicación: Transforma los valores de una única columna (Series) usando un diccionario de sustitución o una función.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['SEV', 'MAD', 'SEV']})
df['Ciudad_Completa'] = df['Ciudad'].map({'SEV': 'Sevilla', 'MAD': 'Madrid'})
print(df)
