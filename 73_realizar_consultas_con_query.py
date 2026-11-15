"""
Ejercicio 73. Realizar consultas sobre los elementos de un objeto DataFrame con la función query.
Explicación: Filtra filas escribiendo condiciones como cadenas de texto legibles, similares a una cláusula WHERE de SQL.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis', 'Marta'], 'Edad': [25, 30, 22], 'Nota': [8.5, 7.0, 9.2]})
resultado_query = df.query('Edad > 23 and Nota >= 8.0')
print(resultado_query)
