"""
Ejercicio 88. Calcular el promedio de los valores de una columna de un DataFrame.
Explicación: Obtiene la media aritmética de los registros de una columna individual.
"""

import pandas as pd

df = pd.DataFrame({'Edad': [25, 30, 22]})
promedio_edad = df['Edad'].mean()
print("Promedio de edad:", promedio_edad)
