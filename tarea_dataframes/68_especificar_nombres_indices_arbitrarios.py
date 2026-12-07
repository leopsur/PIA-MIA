"""
Ejercicio 68. Especificar nombres de índices arbitrarios a un objeto DataFrame.
Explicación: Asigna etiquetas personalizadas a cada fila modificando directamente el atributo index.
"""

import pandas as pd

df = pd.DataFrame({'val': [10, 20, 30]})
df.index = ['fila_1', 'fila_2', 'fila_3']
print(df)
