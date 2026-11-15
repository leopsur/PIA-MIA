"""
Ejercicio 3. Guardar los registros de un DataFrame en un archivo de formato CSV.
Explicación: Exporta el contenido de la tabla a un archivo .csv en disco; index=False evita guardar el índice numérico como una columna extra.
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis', 'Marta'], 'edad': [25, 30, 22]})
df.to_csv('salida.csv', index=False)
print("Archivo 'salida.csv' guardado correctamente.")
