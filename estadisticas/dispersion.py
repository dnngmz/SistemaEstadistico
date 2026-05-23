import numpy as np
import pandas as pd

def calcular_dispersion(datos, media):
    varianza = np.var(datos, ddof=1) 
    desviacion = np.std(datos, ddof=1)
    rango = datos.max() - datos.min()
    coef_variacion = (desviacion / media) * 100

    tabla_disp = pd.DataFrame({
        "X (Muestra)": datos
    })

    tabla_disp["(X - x̄)"] = tabla_disp["X (Muestra)"] - media
    tabla_disp["(X - x̄)²"] = tabla_disp["(X - x̄)"] ** 2
    
    tabla_disp["Varianza"] = varianza
    tabla_disp["Desviación estándar"] = desviacion
    tabla_disp["Coeficiente de variación (%)"] = coef_variacion
    tabla_disp["Rango"] = rango

    return varianza, desviacion, rango, coef_variacion, tabla_disp