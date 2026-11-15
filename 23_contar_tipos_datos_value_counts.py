"""
Ejercicio 23. Calcular el número de tipos de datos por cada categoría con dtype.value_counts.
Explicación: Agrupa y cuenta cuántas columnas pertenecen a cada categoría de tipo de dato en la tabla.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Puntos': [100, 200], 'Nota': [8.5, 7.0]})
conteo_tipos = df.dtypes.value_counts()
print(conteo_tipos)
