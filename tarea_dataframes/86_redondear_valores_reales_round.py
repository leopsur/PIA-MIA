"""
Ejercicio 86. Redondear valores reales con la función DataFrame.round.
Explicación: Ajusta los números decimales de todo el DataFrame a la cantidad de cifras significativas indicada.
"""

import pandas as pd

df_dec = pd.DataFrame({'x': [3.14159, 2.71828]})
redondeado = df_dec.round(2)
print(redondeado)
