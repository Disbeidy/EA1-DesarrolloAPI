# FASE 2: DESARROLLO DE LA API

**INSTRUCCIONES DE EJECUCIÓN PARA EL AGENTE:**

1. Crea un archivo `sensores.json` en la raíz del proyecto. Este archivo actuará como base de datos local y debe contener datos simulados iniciales (mínimo 3 registros iniciales).

2. Crea el archivo del servidor backend llamado `API.py` utilizando el framework **Flask**.

3. Implementa los siguientes endpoints RESTful en `API.py`:
   - `GET /sensors/` -> Retorna la lista completa de sensores.
   - `GET /sensors/<id>` -> Retorna la información de un sensor específico.
   - `POST /sensors/` -> Crea un nuevo registro de sensor en la base de datos JSON.
   - `PUT /sensors/<id>` -> Actualiza un registro existente.
   - `DELETE /sensors/<id>` -> Elimina un registro existente.

4. Implementa las siguientes **VALIDACIONES OBLIGATORIAS** para los métodos POST y PUT:
   - El campo `type` debe pertenecer estrictamente a uno de los siguientes valores: `{temperatura, presión, velocidad}`.
   - El campo `value` debe encontrarse dentro de un rango lógico que corresponda a su tipo (ej. temperatura entre -50 y 150, presión entre 0 y 200, velocidad > 0).
   - El campo `sensor_id` debe ser único al crear (POST). Si ya existe, la API debe rechazar la creación y devolver un error HTTP adecuado (ej. 409 Conflict).

5. Inicia el servidor de la API localmente (asegurándote de que el entorno virtual esté activo).

6. Ejecuta pruebas a los endpoints utilizando comandos HTTP y documenta los comandos exactos ejecutados. Ejemplos esperados:
   - **Windows PowerShell:**
     - `Invoke-RestMethod -Uri http://127.0.0.1:5000/sensors/ -Method GET`
     - `Invoke-RestMethod -Uri http://127.0.0.1:5000/sensors/ -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"sensor_id": "s1", "type": "temperatura", "value": 25.5}'`
   - **Unix (curl):**
     - `curl -X GET http://127.0.0.1:5000/sensors/`
     - `curl -X POST -H "Content-Type: application/json" -d '{"sensor_id": "s1", "type": "temperatura", "value": 25.5}' http://127.0.0.1:5000/sensors/`

7. Crea la carpeta `capturas/` si no existe. Guarda capturas de consola, logs de las peticiones HTTP y las respuestas de estas pruebas en dicho directorio.

8. **ACCIÓN OBLIGATORIA:** Registra todo el progreso de la Fase 2 en `BITACORA.md`. Esto incluye la estructura del JSON, el código de los endpoints, las lógicas de validación desarrolladas, cualquier error encontrado en el proceso, y las salidas exitosas de los comandos de prueba E2E de la API.
