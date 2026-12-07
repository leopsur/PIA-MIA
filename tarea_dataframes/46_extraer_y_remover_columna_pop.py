"""
Ejercicio 46. Extraer y remover una columna por su nombre a través de la función pop.
Explicación: Elimina la columna del DataFrame original y la devuelve simultáneamente como un objeto Series.
"""

import pandas as pd

df = pd.DataFrame({'ID': [101, 102], 'Nombre': ['Ana', 'Luis']})
columna_extraida = df.pop('ID')
print("Columna extraída:\n", columna_extraida)
print("DataFrame restante:\n", df)
