"""
Ejercicio 48. Reemplazar valores que no cumplan una condición a través de la función DataFrame.where.
Explicación: Mantiene los valores donde la condición es True y reemplaza aquellos donde es False por el valor indicado.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
resultado_where = df_num.where(df_num > 10, 0)
print(resultado_where)
