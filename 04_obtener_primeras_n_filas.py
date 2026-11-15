"""
Ejercicio 4. Obtener las primeras n filas de un objeto DataFrame.
Explicación: Sirve para inspeccionar rápidamente el encabezado y los primeros registros de una tabla grande.
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis', 'Marta', 'Carlos'], 'edad': [25, 30, 22, 28]})
print(df.head(2))
