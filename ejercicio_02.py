import statistics

def compare_means(nums):
    if not nums:
        raise ValueError("La lista de números no puede estar vacía.")
    
    # Control de números positivos
    if any(n <= 0 for n in nums):
        raise ValueError("Todos los números de la lista deben ser positivos.")
        
    try:
        mean = statistics.mean(nums)
        harmonic_mean = statistics.harmonic_mean(nums)
        geometric_mean = statistics.geometric_mean(nums)
        pstdev = statistics.pstdev(nums)
        
        # Coeficiente de variación (evitamos división por cero)
        cv = pstdev / mean if mean != 0 else 0.0
        
        return {
            "mean": mean,
            "harmonic_mean": harmonic_mean,
            "geometric_mean": geometric_mean,
            "pstdev": pstdev,
            "cv": cv
        }
    except Exception as e:
        raise Exception(f"Ocurrió un error en los cálculos estadísticos: {e}")

if __name__ == "__main__":
    datos_ejercicio2 = [5, 10, 15, 20, 25]
    
    print("EJERCICIO 2")
    try:
        resultado = compare_means(datos_ejercicio2)
        print(f"Datos: {datos_ejercicio2}\n")
        for métrica, valor in resultado.items():
            print(f"{métrica}: {valor:.4f}")
    except Exception as e:
        print(f"Error: {e}")
