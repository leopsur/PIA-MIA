"""
Ejercicio 34. Obtener registros a partir de sus índices numéricos con iloc.
Explicación: Selecciona filas basándose estrictamente en su posición entera (empezando desde 0).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
primeras_dos = df.iloc[0:2]
print(primeras_dos)
