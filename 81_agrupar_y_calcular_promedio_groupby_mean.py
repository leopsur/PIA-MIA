"""
Ejercicio 81. Agrupar un conjunto de datos y luego calcular su promedio con groupby y mean.
Explicación: Segmenta los datos por una categoría y obtiene la media aritmética de cada grupo.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['Sevilla', 'Madrid', 'Sevilla'], 'Nota': [8.5, 7.0, 9.5]})
promedio_por_ciudad = df.groupby('Ciudad')['Nota'].mean()
print(promedio_por_ciudad)
