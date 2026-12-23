# Monitorización: alertas de cada tren y métricas del sistema.
from config import CONFIG

# Los límites se leen de config.json
VELOCIDAD_MAXIMA = CONFIG["velocidad_maxima_kmh"]     # km/h por tipo de tren
TEMPERATURA_MAXIMA = CONFIG["temperatura_maxima_c"]   # grados centígrados
UMBRAL_PUNTUAL = CONFIG["umbral_retraso_min"]


def revisar_tren(velocidad, temperatura, velocidad_maxima=310):
    alertas = []
    if velocidad > velocidad_maxima:
        alertas.append("Velocidad alta")
    if temperatura > TEMPERATURA_MAXIMA:
        alertas.append("Temperatura alta")
    if not alertas:
        return "Todo normal"
    return "ALERTA: " + ", ".join(alertas)


def revisar_todos(df):
    """Añade la columna 'alerta' revisando cada tren con su velocidad máxima."""
    df = df.copy()
    alertas = []
    for _, tren in df.iterrows():
        maxima = VELOCIDAD_MAXIMA.get(tren["tipo"], 310)
        alertas.append(revisar_tren(tren["velocidad_kmh"], tren["temperatura_c"], maxima))
    df["alerta"] = alertas
    return df


def metricas_sistema(df):
    """Calcula las métricas que se muestran en el panel."""
    total = len(df)
    a_tiempo = int((df["retraso_min"] <= UMBRAL_PUNTUAL).sum())  # hasta 5 min cuenta como puntual
    return {
        "trenes": total,
        "puntualidad_%": round(a_tiempo / total * 100, 1) if total else 0,
        "retraso_medio_min": round(float(df["retraso_min"].mean()), 1) if total else 0,
        "anomalias": int(df["anomalia"].sum()) if "anomalia" in df else 0,
        "alertas": int((df["alerta"] != "Todo normal").sum()) if "alerta" in df else 0,
    }
