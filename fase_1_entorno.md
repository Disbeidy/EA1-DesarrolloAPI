# FASE 1: CONFIGURACIÓN DEL ENTORNO

**INSTRUCCIONES DE EJECUCIÓN PARA EL AGENTE:**

1. Verifica la versión de Python instalada en el sistema actual:
   `python --version`

2. Crea un entorno virtual llamado `venv` en la raíz del proyecto:
   `python -m venv venv`

3. Activa el entorno virtual:
   - **En entorno Windows:** `.\venv\Scripts\activate`
   - **En entorno Unix/MacOS:** `source venv/bin/activate`

4. Instala las dependencias listadas en el archivo `requirements.txt`:
   `pip install -r requirements.txt`

5. Verifica la instalación correcta de todos los paquetes y sus versiones:
   `pip list`

6. **ACCIÓN OBLIGATORIA:** Registra en `BITACORA.md` la versión de Python detectada, el comando utilizado para la creación del entorno virtual, el log de instalación de dependencias y la salida obtenida de `pip list`.
