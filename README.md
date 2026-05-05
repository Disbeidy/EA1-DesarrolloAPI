# Sistema de Monitoreo de Sensores (EA1)

## Descripción General
Este proyecto es una solución integral para el monitoreo de datos de sensores. Consta de una API RESTful desarrollada en **Flask** que maneja la persistencia y validación de datos simulados en tiempo real (temperatura, presión, velocidad), y un **Dashboard Interactivo** construido con **Dash y Plotly** que consume la API para presentar estadísticas y evoluciones temporales de manera visual sin necesidad de recarga manual.

## Prerrequisitos de Software
- **Python 3.8+**
- Navegador web moderno (Chrome, Firefox, Edge).

## Instalación
1. Descarga los archivos del proyecto.
2. Abre una terminal en la raíz de la carpeta.
3. Activa el entorno virtual incluido:
   - Windows: `.\venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
   *(Si el entorno no funciona en tu sistema, crea uno nuevo con `python -m venv venv`)*
4. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```

## Instrucciones de Ejecución

Para iniciar el sistema completo, necesitas ejecutar dos procesos en terminales separadas. Asegúrate de tener el entorno virtual activado en ambas.

### 1. Inicializar la API REST (Backend)
En la primera terminal, ejecuta:
```bash
python API.py
```
*El servidor Flask se iniciará y la API estará disponible en `http://127.0.0.1:5000/sensors/`.*

### 2. Inicializar el Dashboard (Frontend)
En la segunda terminal, ejecuta:
```bash
python Dashboard.py
```
*El aplicativo Dash se levantará. Abre tu navegador y dirígete a `http://127.0.0.1:8050/` para interactuar con los datos.*

## Arquitectura del Proyecto
El ecosistema se divide de la siguiente manera:
- **Backend (Flask):** Gestiona las peticiones HTTP RESTful (GET, POST, PUT, DELETE). Actúa como intermediario validando las entradas (tipo de sensor y valores en rangos lógicos) en `API.py`, y persistiendo los registros en un archivo local `sensores.json` como base de datos.
- **Frontend (Dash/Plotly):** Interfaz gráfica interactiva implementada en `Dashboard.py`. Utiliza el componente `dcc.Interval` para hacer "polling" (solicitudes GET periódicas) a la API cada 2 segundos. Esto refresca el dataset local, recalcula métricas en tiempo real y actualiza los gráficos automáticamente.
