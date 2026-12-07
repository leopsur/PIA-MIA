"""
Ejercicio 10. Obtener los tipos de datos de las columnas de un DataFrame.
Explicación: Muestra qué tipo de dato (int64, float64, object/str, etc.) almacena cada columna.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
print(df.dtypes)
