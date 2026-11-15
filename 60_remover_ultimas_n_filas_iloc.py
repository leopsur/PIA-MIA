"""
Ejercicio 60. Remover las últimas n filas (registros) de un objeto DataFrame usando iloc.
Explicación: Descarta los últimos n registros utilizando índices negativos en el corte.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta', 'Carlos']})
n = 2
sin_ultimas = df.iloc[:-n]
print(sin_ultimas)
