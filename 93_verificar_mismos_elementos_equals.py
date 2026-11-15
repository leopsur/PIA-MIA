"""
Ejercicio 93. Verificar con equals si dos objetos DataFrame contienen los mismos elementos.
Explicación: Compara si dos tablas tienen exactamente la misma forma, etiquetas y valores (tratando dos NaN iguales).
"""

import pandas as pd

m1 = pd.DataFrame([[1, 2], [3, 4]])
m2 = pd.DataFrame([[1, 2], [3, 4]])
m3 = pd.DataFrame([[5, 6], [7, 8]])
print("¿m1 == m2?:", m1.equals(m2))
print("¿m1 == m3?:", m1.equals(m3))
