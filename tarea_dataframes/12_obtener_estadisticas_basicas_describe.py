"""
Ejercicio 12. Obtener estadísticas básicas en un objeto DataFrame con la función describe.
Explicación: Calcula automáticamente conteo, media, desviación estándar, mínimo, cuartiles y máximo de las columnas numéricas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22], 'Nota': [8.5, 7.0, 9.2]})
print(df.describe())
