import matplotlib.pyplot as plt
import io
import base64

def convertir_img():
    img = io.BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()


def generar_histograma(datos):
    plt.figure()
    plt.hist(datos)
    plt.title("Histograma")
    return convertir_img()


def generar_barras(frecuencia):
    plt.figure()
    frecuencia.plot(kind='bar')
    plt.title("Gráfico de Barras")
    return convertir_img()


def generar_lineal(datos):
    plt.figure()
    datos.plot(kind='line')
    plt.title("Gráfico Lineal")
    return convertir_img()


def generar_circular(frecuencia):
    plt.figure()
    frecuencia.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Gráfico Circular")
    plt.ylabel("")
    return convertir_img()


def generar_boxplot(datos):
    plt.figure()
    plt.boxplot(datos)
    plt.title("Boxplot")
    return convertir_img()

def generar_tendencia_movil(datos, media_movil):
    plt.figure(figsize=(8, 4))
    plt.plot(datos.values, label="Datos Originales", alpha=0.5, marker='o', markersize=4)
    plt.plot(media_movil.values, label="Media Móvil (n=3)", color='red', linewidth=2)
    plt.title("Tendencia de Media Móvil")
    plt.legend()
    return convertir_img()