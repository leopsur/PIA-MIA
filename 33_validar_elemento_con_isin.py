"""
Ejercicio 33. Validar con isin si un elemento se halla dentro de un DataFrame.
Explicación: Devuelve una máscara booleana indicando celda por celda si el valor coincide con alguno de la lista dada.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
coincidencias = df.isin(['Ana', 30])
print(coincidencias)
