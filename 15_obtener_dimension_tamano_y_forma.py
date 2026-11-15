"""
Ejercicio 15. Obtener la dimensión, el tamaño, y la forma de un objeto DataFrame.
Explicación: ndim devuelve el número de ejes (2), size el total de celdas y shape una tupla con (filas, columnas).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
print("Dimensión (ndim):", df.ndim)
print("Tamaño total de celdas (size):", df.size)
print("Forma (filas, columnas) (shape):", df.shape)
