"""
Ejercicio 7. Obtener como una lista Python los nombres de las columnas de un DataFrame.
Explicación: Convierte los encabezados del DataFrame en una lista nativa de Python para iterar o manipularla fácilmente.
"""

import pandas as pd

df = pd.DataFrame({'nombre': ['Ana', 'Luis'], 'edad': [25, 30], 'nota': [8.5, 7.0]})
lista_columnas = df.columns.tolist()
print(lista_columnas)
