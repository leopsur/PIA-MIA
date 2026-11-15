"""
Ejercicio 17. Comprobar si un objeto DataFrame está vacío con empty.
Explicación: Devuelve True si el DataFrame no tiene registros (0 filas) o False si contiene datos.
"""

import pandas as pd

df = pd.DataFrame({'Nombre': ['Ana', 'Luis']})
df_vacio = pd.DataFrame()
print("¿df está vacío?:", df.empty)
print("¿df_vacio está vacío?:", df_vacio.empty)
