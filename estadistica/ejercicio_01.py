import statistics

def five_number_summary(nums):
    if not nums:
        raise ValueError("La lista de números no puede estar vacía.")
    
    try:
        minimum = min(nums)
        maximum = max(nums)
        median = statistics.median(nums)
        
        # statistics.quantiles calcula por defecto los cuartiles (n=4)
        quartiles = statistics.quantiles(nums, n=4)
        q1 = quartiles[0]
        q3 = quartiles[2]
        
        return (minimum, q1, median, q3, maximum)
    except Exception as e:
        raise Exception(f"Ocurrió un error al procesar los datos: {e}")

if __name__ == "__main__":
    datos_ejercicio1 = [10, 12, 15, 18, 20, 22, 25, 30, 35, 40]
    
    print("EJERCICIO 1")
    try:
        resultado = five_number_summary(datos_ejercicio1)
        print(f"Datos: {datos_ejercicio1}")
        print(f"Mínimo: {resultado[0]}, Q1: {resultado[1]}, Mediana: {resultado[2]}, Q3: {resultado[3]}, Máximo: {resultado[4]}")
    except Exception as e:
        print(f"Error: {e}")
