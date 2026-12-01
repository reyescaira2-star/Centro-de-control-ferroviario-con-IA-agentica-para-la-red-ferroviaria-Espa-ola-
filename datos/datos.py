datos_madrid = [
    {"tren": "AVE 03061", "origen": "Madrid", "destino": "Barcelona", "retraso": 15},
    {"tren": "ALVIA 04112", "origen": "Madrid", "destino": "Valencia", "retraso": 0},
    {"tren": "CERCANIAS C-1", "origen": "Madrid", "destino": "Alcala", "retraso": 25},
]

def get_retrasos():
    return [d for d in datos_madrid if d["retraso"] > 0]
