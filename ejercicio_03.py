import statistics

def normal_tasks(data, x, p):
    if not data:
        raise ValueError("El conjunto de datos (data) no puede estar vacío.")
        
    try:
        mean = statistics.mean(data)
        pstdev = statistics.pstdev(data)
        
        # Validamos que haya variabilidad en los datos
        if pstdev == 0:
            raise ValueError("La desviación estándar poblacional es 0, los datos no varían.")
        
        # Ajustamos el objeto NormalDist usando media y desviación poblacional
        dist = statistics.NormalDist(mu=mean, sigma=pstdev)
        
        cdf_x = dist.cdf(x)             # P(X <= x)
        inv_cdf_p = dist.inv_cdf(p)     # Inversa de la CDF
        z_score = (x - mean) / pstdev   # Z-score manual
        
        return {
            "normal_dist": dist,
            "cdf": cdf_x,
            "inv_cdf": inv_cdf_p,
            "z_score": z_score
        }
    except Exception as e:
        raise Exception(f"Error al calcular las propiedades de la distribución: {e}")

if __name__ == "__main__":
    datos_ejercicio3 = [14, 16, 18, 20, 22, 24, 26]
    valor_x = 22
    probabilidad_p = 0.85
    
    print("EJERCICIO 3")
    try:
        resultado = normal_tasks(datos_ejercicio3, x=valor_x, p=probabilidad_p)
        print(f"Datos base: {datos_ejercicio3}")
        print(f"Distribución: {resultado['normal_dist']}")
        print(f"Probabilidad P(X <= {valor_x}): {resultado['cdf']:.4f}")
        print(f"Valor para el percentil {probabilidad_p}: {resultado['inv_cdf']:.4f}")
        print(f"Z-score de x={valor_x}: {resultado['z_score']:.4f}")
    except Exception as e:
        print(f"Error: {e}")
