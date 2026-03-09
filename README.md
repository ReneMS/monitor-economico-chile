# Monitor Económico Chile 🇨🇱📈

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)

Una herramienta robusta desarrollada en **Python** para la consulta automatizada de indicadores económicos clave en el contexto chileno (Dólar, UF, UTM). Ideal para profesionales que necesitan seguimiento de valores financieros con almacenamiento histórico automático.

## ✨ Características Principales

- **🔄 Consulta en Tiempo Real:** Integración con la API de [mindicador.cl](https://mindicador.cl/) para obtener valores actualizados.
- **🌎 Localización Completa:** Formateo de fechas adaptado al español (ej: _Lunes 09 de marzo de 2026_).
- **💾 Persistencia de Datos:** Genera y actualiza automáticamente un archivo `historial_economico.csv` estructurado con punto y coma (`;`) para compatibilidad directa con **Excel** en Chile.
- **🛡️ Robustez:** Implementación de _Headers_ de navegación y manejo de _Timeouts_ para evitar bloqueos y errores de red.
- **🏗️ Arquitectura Limpia:** Separación de responsabilidades entre la lógica de red (`api_client.py`) y la interfaz de usuario (`main.py`).

## 📁 Estructura del Proyecto

```text
monitor-economico-chile/
├── api_client.py    # Gestión de peticiones HTTP y conexión con la API
├── main.py          # Lógica de presentación, fechas y escritura de archivos
├── .gitignore       # Archivos excluidos del control de versiones (ej: __pycache__)
└── README.md        # Documentación profesional del proyecto

🛠️ Tecnologías Utilizadas
Python 3.14+

Librería Requests: Gestión de peticiones REST API.

Librería Datetime: Procesamiento de fechas y tiempos locales.

Librería CSV & OS: Manipulación de archivos y persistencia de datos históricos.

🚀 Instalación y Uso
Clonar el repositorio:

Bash
git clone [https://github.com/ReneMS/monitor-economico-chile.git](https://github.com/ReneMS/monitor-economico-chile.git)
cd monitor-economico-chile
Instalar dependencias:

Bash
pip install requests
Ejecutar la aplicación:

Bash
python main.py
📊 Ejemplo de Funcionamiento
Al ejecutar el programa, obtendrás una salida formateada en consola y el registro automático en el archivo local:

Salida en Consola:

Plaintext
📡 Consultando indicadores económicos en Chile...

✅ VALORES DE HOY Lunes 09 de marzo 2026:
---------------------------------------------
💵 Dólar    : $921.76
🏠 UF       : $39841.72
⚖️  UTM      : $69889
---------------------------------------------
💾 Datos guardados en historial_economico.csv
Desarrollado con ❤️ por ReneMS
```
