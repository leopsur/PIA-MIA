"""
Ejercicio 2. Leer un archivo CSV con la función read_csv para crear un DataFrame.
Explicación: Permite importar datos almacenados en archivos de texto separados por comas directamente a un DataFrame.
"""

import pandas as pd
import io

# Simulamos o creamos un CSV para que sea ejecutable directamente
csv_texto = "nombre,edad\nAna,25\nLuis,30\n"
df_csv = pd.read_csv(io.StringIO(csv_texto))
# Para leer desde disco en Ubuntu: df_csv = pd.read_csv('datos.csv')
print(df_csv)
