"""
Ejercicio 32. Comprobar si una columna existe en un DataFrame con el operador Python in.
Explicación: Verifica de forma booleana (True/False) si un encabezado está presente en el DataFrame.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
existe = 'Nota' in df.columns
print("¿Existe 'Nota'?:", existe)
