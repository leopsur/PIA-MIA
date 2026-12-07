"""
Ejercicio 74. Combinar dos DataFrame y dejar en cada columna el valor mínimo de la suma por columna.
Explicación: Usa combine para comparar columna por columna dos tablas y conservar la serie cuya suma total sea menor.
"""

import pandas as pd

d1 = pd.DataFrame({'A': [10, 20], 'B': [5, 5]})
d2 = pd.DataFrame({'A': [5, 10], 'B': [10, 10]})
min_suma = d1.combine(d2, lambda s1, s2: s1 if s1.sum() < s2.sum() else s2)
print(min_suma)
