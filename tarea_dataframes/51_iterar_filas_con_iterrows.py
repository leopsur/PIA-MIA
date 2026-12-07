"""
Ejercicio 51. Iterar cada una de las filas de un DataFrame con la función iterrows.
Explicación: Recorre el DataFrame fila por fila devolviendo el índice y los datos de cada registro como una Series.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
for indice, fila in df.iterrows():
    print(f"Índice {indice}: {fila['Nombre']} ({fila['Edad']} años)")
