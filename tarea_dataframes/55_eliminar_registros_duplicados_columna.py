"""
Ejercicio 55. Eliminar registros duplicados de un DataFrame a partir de una columna.
Explicación: Conserva la primera aparición y borra filas repetidas evaluando únicamente la columna especificada en subset.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['Sevilla', 'Madrid', 'Sevilla'], 'Ventas': [100, 200, 150]})
sin_duplicados = df.drop_duplicates(subset=['Ciudad'])
print(sin_duplicados)
