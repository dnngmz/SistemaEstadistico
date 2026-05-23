from flask import Flask, render_template, request
import pandas as pd

from flask import session
import os

from estadisticas.descriptivas import calcular_media
from estadisticas.dispersion import calcular_dispersion
from estadisticas.posicion import calcular_posicion
from estadisticas.forma import calcular_forma
from estadisticas.especiales import calcular_especiales
from frecuencias.tabla_frecuencias import calcular_frecuencias
from estadisticas.muestreo import aplicar_muestreo
from graficos.graficos import *

app = Flask(__name__)
app.secret_key = "clave_secreta"

@app.route("/", methods=["GET", "POST"])
def index():
    resultados = None
    columnas = None

    TEMP_FILE = "data/temp_df.csv"

    if os.path.exists(TEMP_FILE):
        df = pd.read_csv(TEMP_FILE)
        columnas = df.columns.tolist()
    else:
        df = None

    if request.method == "POST":

        if "archivo" in request.files and request.files["archivo"].filename != "":
            archivo = request.files["archivo"]
            df = pd.read_csv(archivo)

            if not os.path.exists("data"):
                os.makedirs("data")
            df.to_csv(TEMP_FILE, index=False)
            
            columnas = df.columns.tolist()

        if df is not None and "columna" in request.form:
            columna = request.form["columna"]
            tipo_muestreo = request.form.get("muestreo", "aleatorio_simple")

            df_muestra = aplicar_muestreo(df, columna, tipo_muestreo, max_size=200)
            datos = df_muestra[columna]

            media = calcular_media(datos)
            varianza, desviacion, rango, coef_var, tabla_disp = calcular_dispersion(datos, media)
            tabla_pos = calcular_posicion(datos)
            asimetria, curtosis = calcular_forma(datos)
            media_movil, media_geo, media_arm = calcular_especiales(datos)
            tabla_frec, frecuencia_abs = calcular_frecuencias(datos)

            histograma = generar_histograma(datos)
            barras = generar_barras(frecuencia_abs)
            lineal = generar_lineal(datos)
            circular = generar_circular(frecuencia_abs)
            boxplot = generar_boxplot(datos)
            tendencia_movil = generar_tendencia_movil(datos, media_movil)

            clases_tabla = "table table-dark table-hover"

            resultados = {
                "tipo_muestreo": tipo_muestreo,
                "n_muestra": len(datos),
                "media": round(media, 4),
                "varianza": round(varianza, 4),
                "desviacion": round(desviacion, 4),
                "rango": round(rango, 4),
                "coef_var": round(coef_var, 4),
                "asimetria": round(asimetria, 4),
                "curtosis": round(curtosis, 4),
                "media_geo": round(media_geo, 4),
                "media_arm": round(media_arm, 4),
                "tabla_disp": tabla_disp.to_html(classes=clases_tabla, index=False),
                "tabla_pos": tabla_pos.to_html(classes=clases_tabla, index=False),
                "tabla_frec": tabla_frec.to_html(classes=clases_tabla, index=False),
                "histograma": histograma,
                "barras": barras,
                "lineal": lineal,
                "circular": circular,
                "boxplot": boxplot,
                "tendencia_movil": tendencia_movil
            }

    return render_template("index.html", resultados=resultados, columnas=columnas)

@app.route("/probabilidad")
def probabilidad():
    return render_template("probabilidad.html")

@app.route("/contingencia")
def contingencia():
    return render_template("contingencia.html")

if __name__ == "__main__":
    app.run(debug=True)