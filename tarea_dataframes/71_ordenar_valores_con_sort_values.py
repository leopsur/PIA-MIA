"""
Ejercicio 71. Ordenar los valores de las columnas de un DataFrame con sort_values.
Explicación: Ordena las filas según los valores de una columna en orden ascendente o descendente.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Nota': [8.5, 7.0, 9.2]})
df_ordenado = df.sort_values(by='Nota', ascending=False)
print(df_ordenado)
