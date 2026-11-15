"""
Ejercicio 45. Eliminar una fila de un DataFrame con la función drop.
Explicación: Borra uno o varios registros especificando su etiqueta de índice.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
df = df.drop(index=1)
print(df)
