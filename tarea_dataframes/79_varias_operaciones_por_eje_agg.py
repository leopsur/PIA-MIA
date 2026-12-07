"""
Ejercicio 79. Usar la función agg para realizar varias operaciones por un eje de un DataFrame.
Explicación: Calcula múltiples funciones de agregación simultáneamente sobre una o varias columnas.
"""

import pandas as pd

df = pd.DataFrame({'Edad': [25, 30, 22], 'Nota': [8.5, 7.0, 9.2]})
resumen_agg = df.agg({'Edad': ['min', 'max'], 'Nota': ['mean', 'std']})
print(resumen_agg)
