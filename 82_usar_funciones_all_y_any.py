"""
Ejercicio 82. Usar las funciones all y any sobre un objeto DataFrame.
Explicación: all() verifica si todos los valores son verdaderos/distintos de cero; any() verifica si al menos uno lo es.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
print("¿Todos > 0?:\n", (df_num > 0).all())
print("¿Alguno > 20?:\n", (df_num > 20).any())
