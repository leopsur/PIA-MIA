"""
Ejercicio 1. Crear un objeto de la clase DataFrame.
Explicación: Sirve para estructurar datos en formato tabular (filas y columnas etiquetadas) a partir de diccionarios, listas o arreglos.
"""

import pandas as pd

datos = {
    'nombre': ['Ana', 'Luis', 'Marta'],
    'edad': [25, 30, 22],
    'nota': [8.5, 7.0, 9.2]
}
df = pd.DataFrame(datos)
print(df)
