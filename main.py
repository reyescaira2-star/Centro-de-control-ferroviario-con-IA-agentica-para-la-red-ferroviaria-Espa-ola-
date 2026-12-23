# Versión de consola del centro de control (se ejecuta con: python main.py)
import pandas as pd
from datos.datos import cargar_trenes
from agentes.agente import analizar_trenes, responder
from monitorizacion.monitorizacion import revisar_todos, metricas_sistema

print("Centro de control ferroviario")
print("Red Ferroviaria Española (datos de ejemplo)")
print("Estado: Activo")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

df = cargar_trenes()
df = analizar_trenes(df)
df = revisar_todos(df)

print(df[["id", "ruta", "retraso_min", "nivel_retraso", "anomalia", "alerta"]])
print("Métricas:", metricas_sistema(df))

for pregunta in ["¿Qué trenes tienen retraso?", "¿Hay retrasos anómalos?", "¿Qué hago en una emergencia?", "¿Quién ganó el partido?"]:
    print("\nPregunta:", pregunta)
    print("Agente:", responder(pregunta, df))

print("\nMonitorización: OK")
