"""
Ejercicio 37. Seleccionar registros donde los valores de una columna estén en un rango.
Explicación: Filtra las filas cuyos valores numéricos o de fecha caen dentro de un intervalo inclusivo con between.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
en_rango = df[df['Edad'].between(20, 28)]
print(en_rango)
