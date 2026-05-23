import numpy as np
import pandas as pd

def calcular_posicion(datos):
    n = len(datos)
    
    medidas = [
        ("Cuartil 1", "Cuartiles", 1, 4, 25),
        ("Cuartil 2", "Cuartiles", 2, 4, 50),
        ("Cuartil 3", "Cuartiles", 3, 4, 75),
        ("Decil 5", "Deciles", 5, 10, 50),
        ("Decil 9", "Deciles", 9, 10, 90),
        ("Percentil 10", "Percentiles", 10, 100, 10),
        ("Percentil 50", "Percentiles", 50, 100, 50),
        ("Percentil 90", "Percentiles", 90, 100, 90)
    ]
    
    filas = []
    
    for indice, (nombre, tipo, k, divisor, pct) in enumerate(medidas, 1):
        formula = f"{k}({n}+1)/{divisor}"
        posicion_calc = k * (n + 1) / divisor
        resultado = np.percentile(datos, pct)
        
        filas.append({
            "Nº": indice,
            "Muestra (n)": n,
            "Medida": tipo,
            "Detalle": nombre,
            "Fórmula": formula,
            "Posición Fórmula": round(posicion_calc, 2),
            "Resultado": round(resultado, 4)
        })

    tabla_pos = pd.DataFrame(filas)
    return tabla_pos