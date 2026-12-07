"""
Ejercicio 80. Eliminar registros que no cumplan con una condición sobre una columna específica.
Explicación: Filtra o borra por índice las filas que no satisfacen la regla de negocio establecida.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Nota': [8.5, 7.0, 9.2]})
df = df.drop(df[df['Nota'] < 7.5].index)
print(df)
