"""
Ejercicio 22. Cambiar el tipo de una columna de float a int con la función astype.
Explicación: Trunca los decimales y convierte una columna de punto flotante en números enteros.
"""

import pandas as pd

df = pd.DataFrame({'Edad': [25.0, 30.8, 22.4]})
df['Edad'] = df['Edad'].astype(int)
print(df)
print(df.dtypes)
