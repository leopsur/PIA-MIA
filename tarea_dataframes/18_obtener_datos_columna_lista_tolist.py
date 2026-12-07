"""
Ejercicio 18. Obtener los datos de una columna como una lista Python con tolist.
Explicación: Extrae todos los valores de una columna (Series) y los transforma en una lista estándar de Python.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
nombres = df['Nombre'].tolist()
print(nombres, type(nombres))
