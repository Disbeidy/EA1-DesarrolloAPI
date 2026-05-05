# FASE 4: INTEGRACIÓN API + DASHBOARD (PRUEBAS END-TO-END)

**INSTRUCCIONES DE EJECUCIÓN PARA EL AGENTE:**

1. Inicia la ejecución paralela del sistema en terminales/procesos independientes (asegúrate de usar el entorno virtual `venv` para ambos):
   - **Terminal 1:** Ejecuta `python API.py` (Debe levantar el servidor en el puerto 5000).
   - **Terminal 2:** Ejecuta `python Dashboard.py` (Debe levantar la interfaz en el puerto 8050).

2. Abre una **Terminal 3** y simula la ingesta de un nuevo dato enviando una petición HTTP `POST` a la API. Utiliza `curl` o equivalentes en PowerShell:
   - *Ejemplo Unix:* `curl -X POST -H "Content-Type: application/json" -d '{"sensor_id": "s99", "type": "presión", "value": 101.3}' http://127.0.0.1:5000/sensors/`
   - *Ejemplo Windows:* `Invoke-RestMethod -Uri http://127.0.0.1:5000/sensors/ -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"sensor_id": "s99", "type": "presión", "value": 101.3}'`

3. Verifica el comportamiento de actualización del Dashboard:
   - Comprueba mediante el log o las herramientas de desarrollo que la interfaz detectó el nuevo dato en la siguiente ventana del `dcc.Interval`.
   - Verifica que las métricas y la gráfica de línea incorporen este nuevo dato procesado automáticamente, **sin ninguna intervención del usuario ni recarga manual de la página del navegador**.

4. Captura evidencia (logs de respuesta de la terminal 3, logs de los servidores de terminales 1 y 2 que muestren el tráfico de actualización) y almacena estos archivos en `capturas/`.

5. **ACCIÓN OBLIGATORIA:** Elabora un reporte de integración en `BITACORA.md`. Describe paso a paso cómo se inyectó el dato mediante el POST y cómo el ecosistema respondió end-to-end confirmando la sincronía entre Flask y Dash.
