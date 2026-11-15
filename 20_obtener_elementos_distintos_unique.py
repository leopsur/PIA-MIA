"""
Ejercicio 20. Obtener los elementos distintos de una columna de un DataFrame con unique.
Explicación: Devuelve un arreglo con los valores únicos (sin repeticiones) presentes en una columna específica.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['Sevilla', 'Madrid', 'Sevilla', 'Valencia']})
valores_unicos = df['Ciudad'].unique()
print(valores_unicos)
