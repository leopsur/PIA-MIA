"""
Ejercicio 40. Insertar una nueva columna en una posición arbitraria con la función insert.
Explicación: Añade una columna en el índice de posición indicado desplazando las columnas existentes hacia la derecha.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Nota': [8.5, 7.0, 9.2]})
df.insert(1, 'Ciudad', ['Sevilla', 'Madrid', 'Valencia'])
print(df)
