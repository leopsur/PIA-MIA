"""
Ejercicio 90. Calcular el producto punto entre dos objetos DataFrame con la función dot.
Explicación: Realiza la multiplicación matricial estándar entre dos tablas compatibles en dimensiones.
"""

import pandas as pd

m1 = pd.DataFrame([[1, 2], [3, 4]])
m2 = pd.DataFrame([[5, 6], [7, 8]])
producto_punto = m1.dot(m2)
print(producto_punto)
