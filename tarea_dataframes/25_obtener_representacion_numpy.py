"""
Ejercicio 25. Obtener la representación en NumPy de un objeto DataFrame.
Explicación: Extrae los valores subyacentes de la tabla como una matriz multidimensional ndarray de NumPy sin etiquetas.
"""

import pandas as pd

df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
matriz_np = df.to_numpy()
print(matriz_np, type(matriz_np))
