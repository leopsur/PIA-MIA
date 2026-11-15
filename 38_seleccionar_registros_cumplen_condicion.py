"""
Ejercicio 38. Seleccionar registros donde se cumpla una condición para valores de una columna.
Explicación: Aplica un filtro booleano para conservar solo las filas que satisfacen una expresión lógica.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Nota': [8.5, 7.0, 9.2]})
aprobados = df[df['Nota'] >= 8.0]
print(aprobados)
