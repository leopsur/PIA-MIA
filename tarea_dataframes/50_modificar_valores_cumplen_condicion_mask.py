"""
Ejercicio 50. Usar la función mask para modificar los valores que cumplan una condición.
Explicación: Es el inverso de where: reemplaza los valores donde la condición es True y conserva los demás intactos.
"""

import pandas as pd

df_num = pd.DataFrame({'A': [5, 15, 25], 'B': [12, 8, 30]})
resultado_mask = df_num.mask(df_num > 10, 99)
print(resultado_mask)
