import pandas as pd
import numpy as np

def calcular_frecuencias(datos):
    n = len(datos)
    k = int(1 + 3.322 * np.log10(n))

    categorias = pd.cut(datos, bins=k)
    frecuencia_abs = categorias.value_counts().sort_index()

    tabla = pd.DataFrame({
        "Categorías": frecuencia_abs.index,
        "Frecuencia absoluta": frecuencia_abs.values
    })

    tabla["Frecuencia acumulada"] = tabla["Frecuencia absoluta"].cumsum()
    tabla["Frecuencia relativa"] = tabla["Frecuencia absoluta"] / n
    tabla["Frecuencia relativa acumulada"] = tabla["Frecuencia relativa"].cumsum()
    tabla["Frecuencia %"] = tabla["Frecuencia relativa"] * 100
    tabla["% acumulado"] = tabla["Frecuencia %"].cumsum()

    return tabla, frecuencia_abs