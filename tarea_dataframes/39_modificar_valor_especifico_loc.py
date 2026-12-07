"""
Ejercicio 39. Modificar un valor o entrada específico de un objeto DataFrame usando loc.
Explicación: Localiza una celda exacta mediante su etiqueta de fila y columna para sobrescribir su contenido.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Nota': [8.5, 7.0]})
df.loc[0, 'Nota'] = 9.5
print(df)
