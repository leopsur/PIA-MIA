"""
Ejercicio 70. Reiniciar un índice numérico después de eliminar algunos registros con reset_index.
Explicación: Reconstruye una secuencia limpia 0, 1, 2... descartando (drop=True) el índice anterior con huecos.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22]})
df_filtrado = df[df['Edad'] > 24].reset_index(drop=True)
print(df_filtrado)
