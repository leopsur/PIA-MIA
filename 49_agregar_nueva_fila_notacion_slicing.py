"""
Ejercicio 49. Agregar una nueva fila a un DataFrame con notación de slicing.
Explicación: Utiliza un slice abierto al final del índice (len(df):) sobre .loc para anexar filas al DataFrame.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis'], 'Edad': [25, 30]})
df.loc[len(df):] = [['Lucia', 24]]
print(df)
