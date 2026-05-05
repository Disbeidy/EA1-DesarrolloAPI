import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import requests
import datetime

app = dash.Dash(__name__)
app.title = "EA1 Dashboard"

API_URL = "http://127.0.0.1:5000/sensors/"

# Memoria global para almacenar el histórico de datos (simulando una base de datos temporal)
historical_data = []

app.layout = html.Div(style={'fontFamily': 'Arial, sans-serif', 'padding': '20px'}, children=[
    html.H1("Dashboard de Monitoreo de Sensores", style={'textAlign': 'center', 'color': '#2c3e50'}),
    
    html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '20px'}, children=[
        html.Div(style={'width': '30%', 'padding': '10px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
            html.Label("Filtrar por Tipo de Sensor:", style={'fontWeight': 'bold'}),
            dcc.Dropdown(
                id='dropdown-tipo',
                options=[
                    {'label': 'Todos', 'value': 'todos'},
                    {'label': 'Temperatura', 'value': 'temperatura'},
                    {'label': 'Presión', 'value': 'presión'},
                    {'label': 'Velocidad', 'value': 'velocidad'}
                ],
                value='todos',
                clearable=False
            ),
        ]),
        
        html.Div(style={'width': '30%', 'padding': '10px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
            html.Label("Filtrar por ID de Sensor:", style={'fontWeight': 'bold'}),
            dcc.Dropdown(
                id='dropdown-id',
                options=[{'label': 'Todos', 'value': 'todos'}],
                value='todos',
                clearable=False
            ),
        ]),
        
        html.Div(style={'width': '30%', 'padding': '10px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
            html.Label("Historial (número de lecturas base):", style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='slider-tiempo',
                min=5,
                max=50,
                step=5,
                value=20,
                marks={i: str(i) for i in range(5, 51, 15)}
            ),
        ])
    ]),
    
    html.Div(style={'display': 'flex', 'justifyContent': 'space-around', 'padding': '20px', 'backgroundColor': '#e9ecef', 'borderRadius': '10px', 'marginBottom': '20px', 'boxShadow': '0 4px 8px rgba(0,0,0,0.1)'}, children=[
        html.Div(id='indicador-min', style={'textAlign': 'center', 'fontSize': '24px', 'fontWeight': 'bold', 'color': '#dc3545'}),
        html.Div(id='indicador-max', style={'textAlign': 'center', 'fontSize': '24px', 'fontWeight': 'bold', 'color': '#198754'}),
        html.Div(id='indicador-avg', style={'textAlign': 'center', 'fontSize': '24px', 'fontWeight': 'bold', 'color': '#0d6efd'}),
    ]),
    
    html.Div(style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 4px 8px rgba(0,0,0,0.1)'}, children=[
        dcc.Graph(id='grafico-lineas')
    ]),
    
    dcc.Interval(
        id='interval-component',
        interval=2000, # Actualización cada 2 segundos
        n_intervals=0
    )
])

@app.callback(
    [Output('dropdown-id', 'options'),
     Output('grafico-lineas', 'figure'),
     Output('indicador-min', 'children'),
     Output('indicador-max', 'children'),
     Output('indicador-avg', 'children')],
    [Input('interval-component', 'n_intervals'),
     Input('dropdown-tipo', 'value'),
     Input('dropdown-id', 'value'),
     Input('slider-tiempo', 'value')]
)
def update_dashboard(n, tipo_filtro, id_filtro, limite_historial):
    global historical_data
    
    # Consumir la API
    try:
        response = requests.get(API_URL, timeout=1.5)
        if response.status_code == 200:
            data = response.json()
            timestamp = datetime.datetime.now().strftime('%H:%M:%S')
            for sensor in data:
                historical_data.append({
                    'timestamp': timestamp,
                    'sensor_id': sensor['sensor_id'],
                    'type': sensor['type'],
                    'value': sensor['value']
                })
    except Exception as e:
        print(f"Error conectando a la API Flask: {e}")
        
    df = pd.DataFrame(historical_data)
    
    if df.empty:
        return [{'label': 'Todos', 'value': 'todos'}], px.line(title="Esperando datos de la API..."), "Min: N/A", "Max: N/A", "Promedio: N/A"
    
    # Actualizar opciones del dropdown ID basado en los sensores únicos encontrados en el historial
    sensores_disponibles = df['sensor_id'].unique()
    opciones_id = [{'label': 'Todos', 'value': 'todos'}] + [{'label': s, 'value': s} for s in sensores_disponibles]
    
    # Aplicar filtros
    if tipo_filtro != 'todos':
        df = df[df['type'] == tipo_filtro]
        
    if id_filtro != 'todos':
        df = df[df['sensor_id'] == id_filtro]
        
    # Mantener el DataFrame acotado según el slider
    if len(df) > limite_historial * len(sensores_disponibles):
        df = df.tail(limite_historial * len(df['sensor_id'].unique()))
    
    # Calcular indicadores globales para la vista actual
    if not df.empty:
        min_val = df['value'].min()
        max_val = df['value'].max()
        avg_val = df['value'].mean()
        
        texto_min = f"Mínimo global: {min_val:.2f}"
        texto_max = f"Máximo global: {max_val:.2f}"
        texto_avg = f"Promedio: {avg_val:.2f}"
        
        # Crear gráfico de líneas
        fig = px.line(df, x='timestamp', y='value', color='sensor_id', 
                      markers=True, title=f"Evolución de Sensores ({tipo_filtro.capitalize()} - {id_filtro})",
                      labels={'value': 'Valor Medido', 'timestamp': 'Hora', 'sensor_id': 'ID Sensor'},
                      template='plotly_white')
        fig.update_layout(transition_duration=500, margin=dict(l=20, r=20, t=40, b=20))
    else:
        texto_min = "Mínimo: N/A"
        texto_max = "Máximo: N/A"
        texto_avg = "Promedio: N/A"
        fig = px.line(title="No hay datos para los filtros seleccionados.")
        
    return opciones_id, fig, texto_min, texto_max, texto_avg

if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1', port=8050)
