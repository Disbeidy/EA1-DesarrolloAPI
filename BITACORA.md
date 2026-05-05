# BITÁCORA DEL PROYECTO
**EA1 — Desarrollo de un Dashboard básico**

## Fase 1: Configuración del entorno
- **Acción:** Verificación de la versión de Python.
  - **Comando:** `python --version`
  - **Resultado:** Python 3.14.4
- **Acción:** Creación del entorno virtual.
  - **Comando:** `python -m venv venv`
  - **Resultado:** Entorno virtual `venv` creado exitosamente.
- **Acción:** Activación del entorno e instalación de dependencias.
  - **Comandos:** `.\venv\Scripts\activate` seguido de `pip install -r requirements.txt`
  - **Resultado:** Se instalaron correctamente todas las dependencias solicitadas, incluyendo Flask (3.1.3), Dash (4.1.0), Plotly (6.7.0), Pandas (3.0.2) y Requests (2.33.1).
- **Acción:** Verificación de paquetes instalados.
  - **Comando:** `pip list`
  - **Resultado:**
    ```text
    Package            Version
    ------------------ -----------
    blinker            1.9.0
    certifi            2026.4.22
    charset-normalizer 3.4.7
    click              8.3.3
    colorama           0.4.6
    dash               4.1.0
    Flask              3.1.3
    idna               3.13
    importlib_metadata 9.0.0
    itsdangerous       2.2.0
    Jinja2             3.1.6
    MarkupSafe         3.0.3
    narwhals           2.20.0
    nest-asyncio       1.6.0
    numpy              2.4.4
    packaging          26.2
    pandas             3.0.2
    pip                26.0.1
    plotly             6.7.0
    python-dateutil    2.9.0.post0
    requests           2.33.1
    retrying           1.4.2
    setuptools         82.0.1
    six                1.17.0
    typing_extensions  4.15.0
    tzdata             2026.2
    urllib3            2.6.3
    Werkzeug           3.1.8
    zipp               3.23.1
    ```
- **Estado de la Fase 1:** ✅ Completada con éxito.

## Fase 2: Desarrollo de la API
- **Acción:** Creación de base de datos simulada `sensores.json`.
  - **Resultado:** Archivo JSON creado con 3 registros iniciales (temperatura, presión, velocidad).
- **Acción:** Creación del backend Flask `API.py`.
  - **Resultado:** Se implementaron los 5 endpoints requeridos (GET all, GET by id, POST, PUT, DELETE) con las reglas de validación especificadas.
- **Acción:** Inicialización del servidor API.
  - **Comando:** `.\venv\Scripts\python.exe API.py` (Proceso en segundo plano).
  - **Resultado:** La API está corriendo exitosamente en el puerto 5000.
- **Acción:** Pruebas de endpoints con `curl`.
  - **Comandos:** Se ejecutó un script `.bat` para realizar todas las pruebas de API (GET, POST, PUT, DELETE, y validación de errores).
  - **Resultado:** Respuestas HTTP correctas (200, 201, 400, 409). Las salidas se guardaron en la carpeta `/capturas/`.
- **Estado de la Fase 2:** ✅ Completada con éxito.

## Fase 3: Desarrollo del Dashboard
- **Acción:** Creación de `Dashboard.py` utilizando Dash y Plotly.
  - **Resultado:** Archivo creado. Implementado layout con filtros (tipo, ID, slider de histórico), visualización gráfica (líneas temporales) e indicadores calculados en tiempo real (mínimo, máximo y promedio global).
- **Acción:** Implementación de consultas automatizadas a la API.
  - **Resultado:** Se integró un componente `dcc.Interval` que realiza peticiones HTTP GET a la API cada 2000 milisegundos para simular el flujo en tiempo real.
- **Acción:** Ejecución del Dashboard.
  - **Comando:** `.\venv\Scripts\python.exe Dashboard.py` (ejecutado en segundo plano).
  - **Resultado:** Aplicación corriendo en el puerto 8050. Se corrigió un detalle de compatibilidad en la versión 4.1 de Dash (`app.run` en lugar de `run_server`).
- **Acción:** Captura de prueba y funcionamiento.
  - **Resultado:** Se accedió a la UI vía navegador automatizado y se comprobó que los datos históricos se visualizan y actualizan correctamente. Se guardó una grabación visual en la carpeta `/capturas/` (`08_dashboard_ui.webp`).
- **Estado de la Fase 3:** ✅ Completada con éxito.

## Fase 4: Integración API + Dashboard (End-to-End)
- **Acción:** Ejecución concurrente y verificación de estado.
  - **Resultado:** Ambos procesos (API en puerto 5000 y Dashboard en puerto 8050) se encontraban operativos y comunicándose constantemente.
- **Acción:** Inyección de nuevo dato (Evento asíncrono).
  - **Comando:** Se inyectó un nuevo registro de sensor de forma programática (POST de `{"sensor_id": "s99", "type": "presión", "value": 150.5}`).
  - **Resultado:** Se registró la salida de la API en `capturas/09_e2e_post_response.txt`.
- **Acción:** Verificación automatizada de interfaz de usuario.
  - **Resultado:** Mediante el agente autónomo visual, se validó que el Dashboard absorbió exitosamente la inyección de `s99` sin necesidad de recargar la página (`dcc.Interval` lo gestionó a la perfección). Se verificó el renderizado del nuevo punto y la alteración de los indicadores máximos (`150.50`).
  - **Captura:** Se guardó el video como evidencia real del momento de propagación del evento en `capturas/10_e2e_dashboard_update.webp`.
- **Estado de la Fase 4:** ✅ Completada con éxito.

## Fase 5: Preparación de Entrega Final
- **Acción:** Creación de la documentación final para el usuario.
  - **Resultado:** Se generó el archivo `README.md` detallando requerimientos, arquitectura y el procedimiento para inicializar tanto la API como el Dashboard.
- **Acción:** Auditoría y finalización de la Bitácora.
  - **Resultado:** Se comprobó que la `BITACORA.md` refleja fielmente el historial de trabajo paso a paso según las instrucciones.
- **Acción:** Cierre seguro de servicios en red.
  - **Resultado:** Los procesos asociados a los puertos 5000 (Flask) y 8050 (Dash) fueron terminados adecuadamente a nivel de sistema operativo para liberar recursos.
- **Acción:** Sanitización del directorio.
  - **Resultado:** Se procedió con la limpieza de archivos temporales generados por Python (`__pycache__`, `.pytest_cache`) y scripts auxiliares de prueba, asegurando que el espacio contenga únicamente el código fuente, la base de datos `sensores.json`, `/capturas/`, la documentación y el entorno virtual intacto.
- **Estado de la Fase 5:** ✅ Completada con éxito. El proyecto cumple con el "Definition of Done" y está listo para empaquetar o entregar.
