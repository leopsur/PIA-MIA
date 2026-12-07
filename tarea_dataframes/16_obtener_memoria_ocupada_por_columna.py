"""
Ejercicio 16. Obtener la cantidad de memoria ocupada por cada columna en un DataFrame.
Explicación: Mide cuántos bytes consume cada columna en RAM (deep=True calcula el peso real de las cadenas de texto).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
print(df.memory_usage(deep=True))
