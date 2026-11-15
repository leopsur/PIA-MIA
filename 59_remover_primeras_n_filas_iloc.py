"""
Ejercicio 59. Remover las primeras n filas (registros) de un objeto DataFrame usando iloc.
Explicación: Descarta los primeros n registros seleccionando desde la posición n hasta el final.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta', 'Carlos']})
n = 2
sin_primeras = df.iloc[n:]
print(sin_primeras)
