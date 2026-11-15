"""
Ejercicio 91. Calcular la transpuesta de un objeto DataFrame con transpose o T.
Explicación: Intercambia filas por columnas convirtiendo los índices en encabezados y viceversa.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
print("Transpuesta con .T:\n", df.T)
