"""
Ejercicio 44. Agregar una nueva fila a una DataFrame con el método append (deprecado).
Explicación: El método df.append() fue eliminado en Pandas 2.0 por ineficiencia en memoria; hoy se sustituye por pd.concat.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
# Sintaxis antigua (obsoleta): df = df.append({'Nombre': 'Elena', 'Edad': 31}, ignore_index=True)
# Equivalente actual recomendado en Pandas 2.x+:
nueva_fila = pd.DataFrame([{'Nombre': 'Elena', 'Edad': 31}])
df = pd.concat([df, nueva_fila], ignore_index=True)
print(df)
