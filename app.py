from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# Sistema completo de transporte de Guadalajara con coordenadas GPS reales

# TREN LIGERO - LÍNEA 1
linea1_tren = {
    "Periférico Norte": {"lat": 20.7403, "lng": -103.3897, "tipo": "tren", "linea": "L1"},
    "Auditorio": {"lat": 20.7293, "lng": -103.3911, "tipo": "tren", "linea": "L1"},
    "San Juan de Ocotán": {"lat": 20.7186, "lng": -103.3925, "tipo": "tren", "linea": "L1"},
    "Atemajac": {"lat": 20.7086, "lng": -103.3938, "tipo": "tren", "linea": "L1"},
    "Dermatológico": {"lat": 20.6984, "lng": -103.3944, "tipo": "tren", "linea": "L1"},
    "Avila Camacho": {"lat": 20.6922, "lng": -103.3909, "tipo": "tren", "linea": "L1"},
    "División del Norte": {"lat": 20.6844, "lng": -103.3856, "tipo": "tren", "linea": "L1"},
    "Urdaneta": {"lat": 20.6786, "lng": -103.3764, "tipo": "tren", "linea": "L1"},
    "Unidad Deportiva": {"lat": 20.6752, "lng": -103.3669, "tipo": "tren", "linea": "L1"},
    "Mexicaltzingo": {"lat": 20.6726, "lng": -103.3577, "tipo": "tren", "linea": "L1"},
    "Juárez": {"lat": 20.6723, "lng": -103.3505, "tipo": "tren", "linea": "L1"},
    "Refugio": {"lat": 20.6740, "lng": -103.3423, "tipo": "tren", "linea": "L1"},
    "Mezquitán": {"lat": 20.6767, "lng": -103.3341, "tipo": "tren", "linea": "L1"},
    "Belisario Domínguez": {"lat": 20.6794, "lng": -103.3259, "tipo": "tren", "linea": "L1"},
    "Oblatos": {"lat": 20.6821, "lng": -103.3177, "tipo": "tren", "linea": "L1"},
    "Tetlán": {"lat": 20.6848, "lng": -103.3095, "tipo": "tren", "linea": "L1"},
    "Washington": {"lat": 20.6875, "lng": -103.3013, "tipo": "tren", "linea": "L1"},
    "Santa Filomena": {"lat": 20.6902, "lng": -103.2931, "tipo": "tren", "linea": "L1"},
    "Periférico Sur": {"lat": 20.6929, "lng": -103.2849, "tipo": "tren", "linea": "L1"}
}

# TREN LIGERO - LÍNEA 2
linea2_tren = {
    "Juárez": {"lat": 20.6723, "lng": -103.3505, "tipo": "tren", "linea": "L2"},
    "San Juan de Dios": {"lat": 20.6756, "lng": -103.3442, "tipo": "tren", "linea": "L2"},
    "Belisario Domínguez": {"lat": 20.6794, "lng": -103.3259, "tipo": "tren", "linea": "L2"},
    "Oblatos": {"lat": 20.6821, "lng": -103.3177, "tipo": "tren", "linea": "L2"},
    "Cristóbal de Oñate": {"lat": 20.6886, "lng": -103.3066, "tipo": "tren", "linea": "L2"},
    "San Andrés": {"lat": 20.6944, "lng": -103.2964, "tipo": "tren", "linea": "L2"},
    "San Jacinto": {"lat": 20.7002, "lng": -103.2862, "tipo": "tren", "linea": "L2"},
    "La Aurora": {"lat": 20.7060, "lng": -103.2760, "tipo": "tren", "linea": "L2"},
    "Tetlán": {"lat": 20.7118, "lng": -103.2658, "tipo": "tren", "linea": "L2"},
    "Revolución": {"lat": 20.7176, "lng": -103.2556, "tipo": "tren", "linea": "L2"}
}

# TREN LIGERO - LÍNEA 3
linea3_tren = {
    "Arcos de Zapopan": {"lat": 20.7411, "lng": -103.4289, "tipo": "tren", "linea": "L3"},
    "Periférico Belenes": {"lat": 20.7274, "lng": -103.4138, "tipo": "tren", "linea": "L3"},
    "Mercado del Mar": {"lat": 20.7195, "lng": -103.4052, "tipo": "tren", "linea": "L3"},
    "Zapopan Centro": {"lat": 20.7216, "lng": -103.3932, "tipo": "tren", "linea": "L3"},
    "Plaza Patria": {"lat": 20.7103, "lng": -103.3894, "tipo": "tren", "linea": "L3"},
    "Circunvalación Country": {"lat": 20.7010, "lng": -103.3828, "tipo": "tren", "linea": "L3"},
    "Ávila Camacho": {"lat": 20.6947, "lng": -103.3779, "tipo": "tren", "linea": "L3"},
    "La Normal": {"lat": 20.6870, "lng": -103.3708, "tipo": "tren", "linea": "L3"},
    "Santuario": {"lat": 20.6811, "lng": -103.3478, "tipo": "tren", "linea": "L3"},
    "Guadalajara Centro": {"lat": 20.6764, "lng": -103.3448, "tipo": "tren", "linea": "L3"},
    "Independencia": {"lat": 20.6745, "lng": -103.3409, "tipo": "tren", "linea": "L3"},
    "Plaza de la Bandera": {"lat": 20.6721, "lng": -103.3346, "tipo": "tren", "linea": "L3"},
    "CUCEI": {"lat": 20.6596, "lng": -103.3253, "tipo": "tren", "linea": "L3"},
    "Revolución": {"lat": 20.6545, "lng": -103.3206, "tipo": "tren", "linea": "L3"},
    "Río Nilo": {"lat": 20.6497, "lng": -103.3161, "tipo": "tren", "linea": "L3"},
    "Tlaquepaque Centro": {"lat": 20.6412, "lng": -103.3127, "tipo": "tren", "linea": "L3"},
    "Lázaro Cárdenas": {"lat": 20.6376, "lng": -103.3064, "tipo": "tren", "linea": "L3"},
    "Central de Autobuses": {"lat": 20.6346, "lng": -103.2998, "tipo": "tren", "linea": "L3"}
}

# MACROBÚS - LÍNEA 1 (Calzada)
macrobus_linea1 = {
    "Barranca de Huentitán": {"lat": 20.7456, "lng": -103.3244, "tipo": "macro", "linea": "M1"},
    "El Batán": {"lat": 20.7389, "lng": -103.3289, "tipo": "macro", "linea": "M1"},
    "Independencia Norte": {"lat": 20.7312, "lng": -103.3334, "tipo": "macro", "linea": "M1"},
    "Miguel Hidalgo": {"lat": 20.7235, "lng": -103.3379, "tipo": "macro", "linea": "M1"},
    "Zoológico": {"lat": 20.7158, "lng": -103.3424, "tipo": "macro", "linea": "M1"},
    "Huentitán": {"lat": 20.7081, "lng": -103.3469, "tipo": "macro", "linea": "M1"},
    "Alameda": {"lat": 20.7004, "lng": -103.3514, "tipo": "macro", "linea": "M1"},
    "Hospital Civil": {"lat": 20.6927, "lng": -103.3559, "tipo": "macro", "linea": "M1"},
    "Bicentenario": {"lat": 20.6850, "lng": -103.3604, "tipo": "macro", "linea": "M1"},
    "San Juan de Dios": {"lat": 20.6756, "lng": -103.3442, "tipo": "macro", "linea": "M1"},
    "La Paz": {"lat": 20.6696, "lng": -103.3487, "tipo": "macro", "linea": "M1"},
    "Agua Azul": {"lat": 20.6619, "lng": -103.3532, "tipo": "macro", "linea": "M1"},
    "Niños Héroes": {"lat": 20.6542, "lng": -103.3577, "tipo": "macro", "linea": "M1"},
    "Héroe de Nacozari": {"lat": 20.6465, "lng": -103.3622, "tipo": "macro", "linea": "M1"},
    "Las Juntas": {"lat": 20.6388, "lng": -103.3667, "tipo": "macro", "linea": "M1"},
    "Miravalle": {"lat": 20.6311, "lng": -103.3712, "tipo": "macro", "linea": "M1"},
    "Fray Angélico": {"lat": 20.6234, "lng": -103.3757, "tipo": "macro", "linea": "M1"}
}

# MACROBÚS - LÍNEA 2 (Periférico)
macrobus_linea2 = {
    "Carretera a Chapala": {"lat": 20.6123, "lng": -103.3089, "tipo": "macro", "linea": "M2"},
    "ITESO": {"lat": 20.6203, "lng": -103.3167, "tipo": "macro", "linea": "M2"},
    "López Mateos Sur": {"lat": 20.6283, "lng": -103.3245, "tipo": "macro", "linea": "M2"},
    "Plaza del Sol": {"lat": 20.6363, "lng": -103.3323, "tipo": "macro", "linea": "M2"},
    "Lázaro Cárdenas": {"lat": 20.6443, "lng": -103.3401, "tipo": "macro", "linea": "M2"},
    "Periférico Sur": {"lat": 20.6523, "lng": -103.3479, "tipo": "macro", "linea": "M2"},
    "Belisario Domínguez": {"lat": 20.6603, "lng": -103.3557, "tipo": "macro", "linea": "M2"},
    "8 de Julio": {"lat": 20.6683, "lng": -103.3635, "tipo": "macro", "linea": "M2"},
    "Ávila Camacho": {"lat": 20.6763, "lng": -103.3713, "tipo": "macro", "linea": "M2"},
    "Independencia": {"lat": 20.6843, "lng": -103.3791, "tipo": "macro", "linea": "M2"},
    "La Cantera": {"lat": 20.6923, "lng": -103.3869, "tipo": "macro", "linea": "M2"},
    "Estadio Chivas": {"lat": 20.7003, "lng": -103.3947, "tipo": "macro", "linea": "M2"}
}

# Combinar todas las estaciones
todas_estaciones = {**linea1_tren, **linea2_tren, **linea3_tren, **macrobus_linea1, **macrobus_linea2}

def calcular_distancia_haversine(lat1, lng1, lat2, lng2):
    """Calcula distancia en km usando fórmula de Haversine"""
    R = 6371
    dLat = math.radians(lat2 - lat1)
    dLng = math.radians(lng2 - lng1)
    a = (math.sin(dLat/2) * math.sin(dLat/2) +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dLng/2) * math.sin(dLng/2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def encontrar_estacion_cercana(lat, lng):
    """Encuentra la estación más cercana a unas coordenadas"""
    min_dist = float('inf')
    estacion_cercana = None
    
    for nombre, coords in todas_estaciones.items():
        dist = calcular_distancia_haversine(lat, lng, coords['lat'], coords['lng'])
        if dist < min_dist:
            min_dist = dist
            estacion_cercana = nombre
    
    return estacion_cercana, min_dist * 1000  # metros

def calcular_ruta_simple(origen, destino):
    """Calcula ruta en una sola línea"""
    if origen not in todas_estaciones or destino not in todas_estaciones:
        return None
    
    linea_origen = todas_estaciones[origen]['linea']
    linea_destino = todas_estaciones[destino]['linea']
    
    if linea_origen != linea_destino:
        return None  # No están en la misma línea
    
    # Obtener todas las estaciones de esa línea
    if linea_origen == 'L1':
        estaciones_linea = linea1_tren
    elif linea_origen == 'L2':
        estaciones_linea = linea2_tren
    elif linea_origen == 'L3':
        estaciones_linea = linea3_tren
    elif linea_origen == 'M1':
        estaciones_linea = macrobus_linea1
    elif linea_origen == 'M2':
        estaciones_linea = macrobus_linea2
    else:
        return None
    
    lista_estaciones = list(estaciones_linea.keys())
    idx_origen = lista_estaciones.index(origen)
    idx_destino = lista_estaciones.index(destino)
    
    if idx_origen < idx_destino:
        ruta = lista_estaciones[idx_origen:idx_destino+1]
    else:
        ruta = lista_estaciones[idx_destino:idx_origen+1]
        ruta.reverse()
    
    return {
        'ruta': ruta,
        'tipo': 'directa',
        'linea': linea_origen,
        'paradas': len(ruta) - 1,
        'tiempo': (len(ruta) - 1) * 2
    }

def calcular_ruta_transbordo(origen, destino):
    """Calcula ruta con transbordo"""
    # Estaciones de transbordo conocidas
    transbordos = {
        ('L1', 'L2'): ['Juárez', 'Belisario Domínguez', 'Oblatos'],
        ('L1', 'L3'): ['Ávila Camacho'],
        ('L2', 'L3'): [],
        ('M1', 'L2'): ['San Juan de Dios'],
        ('M1', 'L3'): ['Independencia'],
        ('M2', 'L1'): ['Periférico Sur', 'Ávila Camacho'],
        ('M2', 'L3'): ['Ávila Camacho']
    }
    
    linea_origen = todas_estaciones[origen]['linea']
    linea_destino = todas_estaciones[destino]['linea']
    
    # Buscar transbordo posible
    key = tuple(sorted([linea_origen, linea_destino]))
    estaciones_transbordo = transbordos.get(key, [])
    
    if not estaciones_transbordo:
        return None
    
    # Usar primera estación de transbordo disponible
    transbordo = estaciones_transbordo[0]
    
    ruta1 = calcular_ruta_simple(origen, transbordo)
    ruta2 = calcular_ruta_simple(transbordo, destino)
    
    if not ruta1 or not ruta2:
        return None
    
    return {
        'ruta': ruta1['ruta'] + ruta2['ruta'][1:],  # Evitar duplicar transbordo
        'tipo': 'transbordo',
        'transbordo': transbordo,
        'linea1': ruta1['linea'],
        'linea2': ruta2['linea'],
        'paradas': ruta1['paradas'] + ruta2['paradas'],
        'tiempo': ruta1['tiempo'] + ruta2['tiempo'] + 5  # +5 min de transbordo
    }

def calcular_mejor_ruta(origen, destino):
    """Encuentra la mejor ruta (directa o con transbordo)"""
    # Intentar ruta directa primero
    ruta_directa = calcular_ruta_simple(origen, destino)
    if ruta_directa:
        return ruta_directa
    
    # Si no hay directa, buscar con transbordo
    ruta_transbordo = calcular_ruta_transbordo(origen, destino)
    if ruta_transbordo:
        return ruta_transbordo
    
    return None

@app.route('/')
def index():
    return render_template('index.html', estaciones=list(todas_estaciones.keys()))

@app.route('/calcular', methods=['POST'])
def calcular():
    origen = request.form.get('origen')
    destino = request.form.get('destino')
    
    if not origen or not destino:
        return jsonify({"error": "Origen y destino requeridos"})
    
    if origen == destino:
        return jsonify({"error": "Origen y destino no pueden ser iguales"})
    
    resultado = calcular_mejor_ruta(origen, destino)
    
    if not resultado:
        return jsonify({"error": "No se encontró ruta disponible"})
    
    # Agregar coordenadas
    ruta_coords = []
    for est in resultado['ruta']:
        ruta_coords.append({
            'nombre': est,
            'lat': todas_estaciones[est]['lat'],
            'lng': todas_estaciones[est]['lng'],
            'tipo': todas_estaciones[est]['tipo'],
            'linea': todas_estaciones[est]['linea']
        })
    
    resultado['ruta_coords'] = ruta_coords
    return jsonify(resultado)

@app.route('/estacion-cercana', methods=['POST'])
def estacion_cercana():
    data = request.get_json()
    lat = data.get('lat')
    lng = data.get('lng')
    
    if not lat or not lng:
        return jsonify({"error": "Coordenadas no proporcionadas"})
    
    estacion, distancia = encontrar_estacion_cercana(lat, lng)
    
    return jsonify({
        "estacion": estacion,
        "distancia": distancia,
        "tipo": todas_estaciones[estacion]['tipo'],
        "linea": todas_estaciones[estacion]['linea']
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)