"""
Ejercicio 78. Usar groupby para agrupar datos por una columna específica y contar la cantidad de elementos.
Explicación: Agrupa los registros por categorías de una columna y cuenta cuántos elementos hay en cada grupo.
"""

import pandas as pd

df = pd.DataFrame({'Ciudad': ['Sevilla', 'Madrid', 'Sevilla', 'Valencia'], 'Nombre': ['Ana', 'Luis', 'Marta', 'Carlos']})
conteo_ciudad = df.groupby('Ciudad').size()
print(conteo_ciudad)
