# FASE 3: DESARROLLO DEL DASHBOARD

**INSTRUCCIONES DE EJECUCIÓN PARA EL AGENTE:**

1. Crea el archivo principal del frontend llamado `Dashboard.py` utilizando los frameworks **Dash** y **Plotly**.

2. Implementa un mecanismo de sondeo (polling) para consumir automáticamente la API cada 2 segundos. Utiliza obligatoriamente el componente `dcc.Interval` para esta tarea.

3. La interfaz de usuario del Dashboard debe ser estructurada y contener obligatoriamente los siguientes componentes:
   - Un componente `Dropdown` para filtrar los datos visualizados por **tipo de sensor**.
   - Un componente `Dropdown` para seleccionar y visualizar un **sensor_id** específico.
   - Un componente `Slider` de tiempo o rango para ajustar el intervalo temporal de los datos.
   - Un gráfico principal de líneas (`dcc.Graph`) que muestre la evolución temporal de los valores censados.
   - Indicadores numéricos, tarjetas o componentes tipo KPI que muestren las siguientes estadísticas calculadas de los datos en pantalla:
     - Valor **mínimo**
     - Valor **máximo**
     - Valor **promedio**

4. Ejecuta el servidor del Dashboard localmente. El aplicativo debe renderizarse correctamente y estar disponible en la dirección `http://127.0.0.1:8050`.

5. Toma capturas de pantalla de la interfaz cargada o guarda los logs del arranque exitoso del servidor Dash en el directorio `capturas/`.

6. **ACCIÓN OBLIGATORIA:** Registra detalladamente en `BITACORA.md` la construcción del layout del Dashboard, la lógica implementada en los callbacks de Dash para conectar los filtros, el estado de la comunicación inicial con la API Flask, y la resolución de cualquier problema de renderizado de componentes.
