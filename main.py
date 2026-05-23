import pandas as pd

from estadisticas.descriptivas import calcular_media
from estadisticas.dispersion import calcular_dispersion
from estadisticas.posicion import calcular_posicion
from estadisticas.forma import calcular_forma
from estadisticas.especiales import calcular_especiales

from frecuencias.tabla_frecuencias import calcular_frecuencias
from graficos.graficos import *

# Cargar dataset
df = pd.read_csv("data/Registros de Ventas de Articulos.csv")

columna = "Cantidad Vendida"
datos = df[columna]


media = calcular_media(datos)

varianza, desviacion, rango, coef_variacion, tabla_disp = calcular_dispersion(datos, media)

tabla_pos = calcular_posicion(datos)

asimetria, curtosis = calcular_forma(datos)

media_movil, media_geo, media_arm = calcular_especiales(datos)

tabla_frec, frecuencia_abs = calcular_frecuencias(datos)


print("Media:", media)
print("Varianza:", varianza)
print("Desviación:", desviacion)
print("Rango:", rango)
print("Coeficiente de variación:", coef_variacion)

print(tabla_pos)
print(tabla_disp)
print(tabla_frec)

histograma(datos, columna)
boxplot(datos, columna)
barras(frecuencia_abs)
lineal(datos)
circular(frecuencia_abs)