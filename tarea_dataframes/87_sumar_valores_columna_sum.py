"""
Ejercicio 87. Sumar los valores de una columna de un DataFrame con sum.
Explicación: Calcula la suma total de todos los elementos numéricos de una columna específica.
"""

import pandas as pd

df = pd.DataFrame({'Nota': [8.5, 7.0, 9.2]})
suma_notas = df['Nota'].sum()
print("Suma total de notas:", suma_notas)
