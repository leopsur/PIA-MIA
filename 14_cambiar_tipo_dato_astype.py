"""
Ejercicio 14. Cambiar el tipo de dato de una o más columnas con astype.
Explicación: Convierte explícitamente el tipo de almacenamiento de una columna (por ejemplo, de entero a flotante).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
df['Edad'] = df['Edad'].astype('float64')
print(df.dtypes)
