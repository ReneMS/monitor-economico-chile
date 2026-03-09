from api_client import obtener_indicadores
from datetime import datetime
import csv
import os

def obtener_fecha_formateada():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", 
             "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    ahora = datetime.now()
    return f"{dias[ahora.weekday()]} {ahora.strftime('%d')} de {meses[ahora.month - 1]} {ahora.year}"

def guardar_en_csv(fecha, dolar, uf, utm):
    archivo = "historial_economico.csv"
    # Verificar si el archivo ya existe para saber si escribir el encabezado
    existe = os.path.isfile(archivo)
    
    try:
        with open(archivo, mode='a', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f, delimiter=';') # Usamos punto y coma para Excel en Chile
            if not existe:
                escritor.writerow(["Fecha", "Dolar", "UF", "UTM"])
            
            escritor.writerow([fecha, dolar, uf, utm])
        print(f"💾 Datos guardados en {archivo}")
    except Exception as e:
        print(f"⚠️ No se pudo guardar el archivo: {e}")

def mostrar_resumen():
    fecha_hoy = obtener_fecha_formateada()
    print(f"📡 Consultando indicadores económicos en Chile...")
    
    datos = obtener_indicadores()
    
    if datos:
        dolar = datos['dolar']['valor']
        uf = datos['uf']['valor']
        utm = datos['utm']['valor']
        #formato
        print(f"\n✅ VALORES DE HOY {fecha_hoy}:")
        print("-" * 45)
        print(f"💵 {'Dólar':<8} : ${dolar}")
        print(f"🏠 {'UF':<8} : ${uf}")
        print(f"⚖️  {'UTM':<8} : ${utm}")
        print("-" * 45)
        
        # Llamamos a la función para guardar
        fecha_simple = datetime.now().strftime("%Y-%m-%d")
        guardar_en_csv(fecha_simple, dolar, uf, utm)
    else:
        print("❌ No se pudo obtener la información.")

if __name__ == "__main__":
    mostrar_resumen()