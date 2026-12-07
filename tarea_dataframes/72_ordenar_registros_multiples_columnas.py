"""
Ejercicio 72. Ordenar los registros de un DataFrame por múltiples columnas.
Explicación: Establece criterios de ordenación jerárquicos (si hay empate en la primera columna, desempata con la segunda).
"""

import pandas as pd

df = pd.DataFrame({
    'Ciudad': ['Sevilla', 'Madrid', 'Sevilla'],
    'Nombre': ['Ana', 'Luis', 'Marta'],
    'Nota': [8.5, 7.0, 9.2]
})
df_multi_orden = df.sort_values(by=['Ciudad', 'Nota'], ascending=[True, False])
print(df_multi_orden)
