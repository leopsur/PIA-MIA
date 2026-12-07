"""
Ejercicio 5. Obtener las últimas n filas de un objeto DataFrame.
Explicación: Permite revisar los registros finales del DataFrame para verificar cómo terminan los datos.
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis', 'Marta', 'Carlos'], 'edad': [25, 30, 22, 28]})
print(df.tail(2))
