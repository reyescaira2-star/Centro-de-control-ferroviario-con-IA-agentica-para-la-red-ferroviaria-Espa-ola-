import pandas as pd

def cargar_trenes():
    datos = [
        {"id": "AVE-101", "ruta": "Madrid - Barcelona", "retraso_min": 5, "estado": "A tiempo"},
        {"id": "AVE-102", "ruta": "Madrid - Valencia", "retraso_min": 25, "estado": "Retraso"},
        {"id": "AVE-103", "ruta": "Madrid - Sevilla", "retraso_min": 0, "estado": "A tiempo"},
        {"id": "AVE-104", "ruta": "Barcelona - Sevilla", "retraso_min": 40, "estado": "Incidencia"},
        {"id": "AVE-105", "ruta": "Valencia - Madrid", "retraso_min": 10, "estado": "A tiempo"},
    ]
    return pd.DataFrame(datos)
