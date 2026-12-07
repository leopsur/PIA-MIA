"""
Ejercicio 21. Obtener los tipos de datos de las columnas de un DataFrame con dtypes.
Explicación: Accede directamente a la Serie que mapea cada nombre de columna con su tipo NumPy/Pandas.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
tipos = df.dtypes
print(tipos)
