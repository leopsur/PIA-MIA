"""
Ejercicio 13. Obtener las columnas de un determinado tipo de dato con select_dtypes.
Explicación: Filtra el DataFrame devolviendo únicamente las columnas que coincidan con los tipos indicados (por ejemplo, solo números).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
solo_numeros = df.select_dtypes(include=['number'])
print(solo_numeros)
