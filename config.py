# Carga la configuración del proyecto desde config.json.
# Así los umbrales se cambian en un archivo aparte, sin tocar el código.
# Este proyecto no usa claves ni contraseñas. Si algún día las necesita,
# irían en .streamlit/secrets.toml, que está en .gitignore y no se sube a GitHub.
import json
import os

ARCHIVO_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

# Valores por defecto, por si falta el archivo o alguna clave
POR_DEFECTO = {
    "umbral_retraso_min": 5,
    "umbral_anomalia_min": 15,
    "puntuacion_z_maxima": 2,
    "temperatura_maxima_c": 80,
    "velocidad_maxima_kmh": {"AVE": 310, "ALVIA": 250, "Cercanías": 140},
    "largo_maximo_pregunta": 300,
}


def cargar_config():
    config = dict(POR_DEFECTO)
    if os.path.exists(ARCHIVO_CONFIG):
        with open(ARCHIVO_CONFIG, encoding="utf-8") as f:
            config.update(json.load(f))
    return config


CONFIG = cargar_config()
