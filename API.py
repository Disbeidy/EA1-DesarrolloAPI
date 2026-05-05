import json
import os
from flask import Flask, request, jsonify

app = Flask(__name__)
DATA_FILE = 'sensores.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def validate_sensor_data(data, is_new=True, existing_ids=None):
    if not data:
        return False, "Cuerpo de la petición vacío o JSON inválido."
    
    if is_new:
        if 'sensor_id' not in data:
            return False, "El campo 'sensor_id' es obligatorio."
        if existing_ids and data['sensor_id'] in existing_ids:
            return False, f"El sensor_id '{data['sensor_id']}' ya existe."
            
    if 'type' in data:
        valid_types = ['temperatura', 'presión', 'velocidad']
        if data['type'] not in valid_types:
            return False, f"Tipo de sensor inválido. Debe ser uno de: {', '.join(valid_types)}"
            
    if 'type' in data and 'value' in data:
        val = data['value']
        t = data['type']
        if not isinstance(val, (int, float)):
            return False, "El campo 'value' debe ser numérico."
            
        if t == 'temperatura' and not (-50 <= val <= 150):
            return False, "La temperatura debe estar entre -50 y 150."
        elif t == 'presión' and not (0 <= val <= 200):
            return False, "La presión debe estar entre 0 y 200."
        elif t == 'velocidad' and val < 0:
            return False, "La velocidad debe ser mayor o igual a 0."
            
    return True, ""

@app.route('/sensors/', methods=['GET'])
def get_sensors():
    data = load_data()
    return jsonify(data), 200

@app.route('/sensors/<sensor_id>', methods=['GET'])
def get_sensor(sensor_id):
    data = load_data()
    sensor = next((s for s in data if s['sensor_id'] == sensor_id), None)
    if sensor:
        return jsonify(sensor), 200
    return jsonify({"error": "Sensor no encontrado"}), 404

@app.route('/sensors/', methods=['POST'])
def create_sensor():
    data = load_data()
    new_sensor = request.get_json()
    
    existing_ids = [s['sensor_id'] for s in data]
    is_valid, error_msg = validate_sensor_data(new_sensor, is_new=True, existing_ids=existing_ids)
    
    if not is_valid:
        # Enviar 409 Conflict si el error es que ya existe
        if "ya existe" in error_msg:
            return jsonify({"error": error_msg}), 409
        return jsonify({"error": error_msg}), 400
        
    data.append(new_sensor)
    save_data(data)
    return jsonify({"message": "Sensor creado exitosamente", "sensor": new_sensor}), 201

@app.route('/sensors/<sensor_id>', methods=['PUT'])
def update_sensor(sensor_id):
    data = load_data()
    sensor_idx = next((i for i, s in enumerate(data) if s['sensor_id'] == sensor_id), None)
    
    if sensor_idx is None:
        return jsonify({"error": "Sensor no encontrado"}), 404
        
    update_data = request.get_json()
    
    # Combinamos la data actual con la nueva para validar
    test_data = data[sensor_idx].copy()
    test_data.update(update_data)
    
    is_valid, error_msg = validate_sensor_data(test_data, is_new=False)
    
    if not is_valid:
        return jsonify({"error": error_msg}), 400
        
    data[sensor_idx].update(update_data)
    save_data(data)
    return jsonify({"message": "Sensor actualizado exitosamente", "sensor": data[sensor_idx]}), 200

@app.route('/sensors/<sensor_id>', methods=['DELETE'])
def delete_sensor(sensor_id):
    data = load_data()
    sensor_idx = next((i for i, s in enumerate(data) if s['sensor_id'] == sensor_id), None)
    
    if sensor_idx is None:
        return jsonify({"error": "Sensor no encontrado"}), 404
        
    deleted_sensor = data.pop(sensor_idx)
    save_data(data)
    return jsonify({"message": "Sensor eliminado exitosamente", "sensor": deleted_sensor}), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
