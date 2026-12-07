"""
Ejercicio 56. Cambiar el orden de las filas de forma aleatoria con la función sample.
Explicación: Baraja todos los registros del DataFrame (frac=1 toma el 100 % de las filas en orden aleatorio).
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta', 'Carlos']})
df_aleatorio = df.sample(frac=1, random_state=42).reset_index(drop=True)
print(df_aleatorio)
