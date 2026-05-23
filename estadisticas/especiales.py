import numpy as np

def calcular_especiales(datos):
    media_movil = datos.rolling(window=3).mean()
    media_geometrica = np.exp(np.mean(np.log(datos[datos > 0])))
    media_armonica = len(datos) / np.sum(1 / datos)

    return media_movil, media_geometrica, media_armonica