"""
Ejercicio 11. Mostrar un reporte con la información básica de un objeto DataFrame.
Explicación: Ofrece un resumen técnico: número de filas, nombre de columnas, conteo de valores no nulos, tipos de datos y uso de memoria.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30], 'Nota': [8.5, 7.0]})
df.info()
