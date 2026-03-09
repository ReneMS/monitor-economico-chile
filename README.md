# Monitor Económico Chile 🇨🇱📈

Una herramienta robusta en Python para consultar indicadores económicos clave en Chile (Dólar, UF, UTM) en tiempo real, con capacidad de almacenamiento histórico.

## ✨ Características

- **Consumo de API:** Integración con `mindicador.cl` para datos actualizados.
- **Formateo de Localización:** Fechas y nombres de indicadores totalmente en español.
- **Persistencia de Datos:** Guarda automáticamente cada consulta en un archivo `historial_economico.csv` (compatible con Excel).
- **Código Limpio:** Separación de responsabilidades entre la lógica de red (`api_client.py`) y la interfaz de usuario (`main.py`).

## 🛠️ Tecnologías Utilizadas

- **Python 3.14**
- **Librería Requests:** Para manejo de peticiones HTTP.
- **Librería Datetime:** Para gestión de fechas locales.
- **Librería CSV:** Para el manejo del historial de datos.

## 🚀 Cómo usarlo

1. Clona el repositorio.
2. Instala las dependencias:
   ```bash
   pip install requests
   ```
3. Ejecuta el programa:
   ```bash
   python main.py
   ```
4. Consulta los indicadores económicos y revisa el archivo `historial_economico.csv` para ver el historial de consultas.
