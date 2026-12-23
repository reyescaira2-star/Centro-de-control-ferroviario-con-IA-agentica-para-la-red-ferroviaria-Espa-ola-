# Lectura y limpieza de los datos de trenes.
# IMPORTANTE: son DATOS DE EJEMPLO creados para el proyecto (rutas con origen
# o destino en Madrid). No son datos reales de Renfe ni de Adif.
import os
import random
import pandas as pd

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO = os.path.join(CARPETA, "trenes_ejemplo.csv")

# Copia de respaldo por si no se encuentra el CSV
DATOS_RESPALDO = [
    {"id": "AVE-101", "tipo": "AVE", "ruta": "Madrid - Barcelona", "hora_salida": "07:00", "retraso_min": 5, "estado": "A tiempo", "velocidad_kmh": 298, "temperatura_c": 62},
    {"id": "AVE-102", "tipo": "AVE", "ruta": "Madrid - Valencia", "hora_salida": "07:30", "retraso_min": 25, "estado": "Retraso", "velocidad_kmh": 240, "temperatura_c": 71},
    {"id": "AVE-103", "tipo": "AVE", "ruta": "Madrid - Sevilla", "hora_salida": "08:00", "retraso_min": 0, "estado": "A tiempo", "velocidad_kmh": 295, "temperatura_c": 60},
    {"id": "AVE-104", "tipo": "AVE", "ruta": "Barcelona - Sevilla", "hora_salida": "08:15", "retraso_min": 40, "estado": "Incidencia", "velocidad_kmh": 0, "temperatura_c": 85},
    {"id": "AVE-105", "tipo": "AVE", "ruta": "Valencia - Madrid", "hora_salida": "08:30", "retraso_min": 10, "estado": "A tiempo", "velocidad_kmh": 285, "temperatura_c": 64},
]


def limpiar_datos(df):
    """Limpia la tabla: quita duplicados, rellena vacíos y corrige valores imposibles."""
    df = df.drop_duplicates(subset="id", keep="first")
    df["retraso_min"] = pd.to_numeric(df["retraso_min"], errors="coerce").fillna(0)
    df["retraso_min"] = df["retraso_min"].clip(lower=0).astype(int)  # un retraso no puede ser negativo
    df["velocidad_kmh"] = pd.to_numeric(df["velocidad_kmh"], errors="coerce").fillna(0).astype(int)
    df["temperatura_c"] = pd.to_numeric(df["temperatura_c"], errors="coerce").fillna(0).astype(int)
    df["estado"] = df["estado"].fillna("Sin dato")
    return df.reset_index(drop=True)


def cargar_trenes(simular=False):
    """Lee el CSV de ejemplo, lo limpia y lo devuelve como DataFrame.
    Si simular=True, cambia un poco los retrasos para imitar una nueva lectura."""
    if os.path.exists(ARCHIVO):
        df = pd.read_csv(ARCHIVO)
    else:
        df = pd.DataFrame(DATOS_RESPALDO)
    df = limpiar_datos(df)

    if simular:
        for i in df.index:
            if df.loc[i, "estado"] != "Incidencia":
                cambio = random.randint(-5, 12)
                df.loc[i, "retraso_min"] = max(0, int(df.loc[i, "retraso_min"]) + cambio)
                if df.loc[i, "retraso_min"] >= 15:
                    df.loc[i, "estado"] = "Retraso"
                else:
                    df.loc[i, "estado"] = "A tiempo"
    return df
