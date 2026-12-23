# Agente que analiza los retrasos y responde preguntas en lenguaje natural.
# No usa APIs de pago: funciona con reglas, estadística sencilla y el RAG de protocolos.
from rag.rag import buscar_protocolo, normalizar
from config import CONFIG

# Los umbrales se leen de config.json
UMBRAL_RETRASO = CONFIG["umbral_retraso_min"]       # más de 5 min se considera retraso
UMBRAL_ANOMALIA = CONFIG["umbral_anomalia_min"]     # desde 15 min el retraso es anómalo
Z_MAXIMA = CONFIG["puntuacion_z_maxima"]
LARGO_MAXIMO = CONFIG["largo_maximo_pregunta"]
GUARDRAIL = "Guardrail activo:"

# Acciones que el agente NO puede hacer (solo informa, no controla la red)
ACCIONES_PROHIBIDAS = ["detener", "deten ", "parar ", "para el tren", "cancela", "borra",
                       "elimina", "modifica", "apaga", "desvia", "contrasena", "password"]
PALABRAS_TEMA = ["tren", "trenes", "retras", "anomal", "estado", "resumen", "alerta", "ruta",
                 "protocolo", "incidencia", "emergencia", "ave", "alvia", "cercanias",
                 "puntual", "velocidad", "temperatura", "averia", "accidente"]


def analizar_trenes(df):
    """Detecta retrasos anómalos.
    Un retraso es anómalo si supera el umbral fijo (15 min) o si se aleja mucho
    de la media del resto de trenes (puntuación z mayor que 2)."""
    df = df.copy()
    media = df["retraso_min"].mean()
    desviacion = df["retraso_min"].std()
    if desviacion and desviacion > 0:
        df["puntuacion_z"] = ((df["retraso_min"] - media) / desviacion).round(2)
    else:
        df["puntuacion_z"] = 0.0
    df["anomalia"] = (df["retraso_min"] >= UMBRAL_ANOMALIA) | (df["puntuacion_z"] > Z_MAXIMA)

    niveles = []
    for r in df["retraso_min"]:
        if r <= UMBRAL_RETRASO:
            niveles.append("Normal")
        elif r < UMBRAL_ANOMALIA:
            niveles.append("Leve")
        else:
            niveles.append("Grave")
    df["nivel_retraso"] = niveles
    return df


def _lista(trenes):
    return ", ".join(f"{t['id']} {t['ruta']} ({t['retraso_min']} min)" for _, t in trenes.iterrows())


def responder(pregunta, datos):
    """Responde una pregunta sobre los trenes. 'datos' es el DataFrame ya analizado."""
    if not pregunta or not pregunta.strip():
        return f"{GUARDRAIL} escribe una pregunta sobre los trenes."
    if len(pregunta) > LARGO_MAXIMO:
        return f"{GUARDRAIL} la pregunta es muy larga. Escríbela en menos de {LARGO_MAXIMO} caracteres."

    p = normalizar(pregunta)
    protocolo = buscar_protocolo(pregunta)

    # Guardrail 1: el agente no ejecuta acciones sobre la red
    if any(a in p for a in ACCIONES_PROHIBIDAS):
        texto = (f"{GUARDRAIL} solo puedo informar y recomendar; no puedo ejecutar acciones "
                 "sobre la red. Esa decisión la toma el personal de control central.")
        if protocolo:
            texto += f"\n\n{protocolo}"
        return texto

    respuesta = None

    # Pregunta sobre un tren concreto (por ejemplo AVE-102)
    for _, t in datos.iterrows():
        if normalizar(t["id"]) in p:
            respuesta = (f"El tren {t['id']} ({t['ruta']}, salida {t['hora_salida']}) lleva "
                         f"{t['retraso_min']} min de retraso. Estado: {t['estado']}.")
            if t.get("anomalia"):
                respuesta += " Es un retraso anómalo."
            if "alerta" in t and t["alerta"] != "Todo normal":
                respuesta += f" {t['alerta']}."
            break

    if respuesta is None and "anomal" in p:
        anomalos = datos[datos["anomalia"]]
        respuesta = (f"Detecté {len(anomalos)} retrasos anómalos: {_lista(anomalos)}."
                     if len(anomalos) else "No hay retrasos anómalos en este momento.")

    elif respuesta is None and ("retras" in p or "tarde" in p):
        retrasados = datos[datos["retraso_min"] > UMBRAL_RETRASO]
        respuesta = (f"Hay {len(retrasados)} trenes con retraso: {_lista(retrasados)}."
                     if len(retrasados) else "No hay trenes con retraso en este momento.")

    elif respuesta is None and "alerta" in p and "alerta" in datos:
        con_alerta = datos[datos["alerta"] != "Todo normal"]
        respuesta = ("Trenes con alerta: " + ", ".join(f"{t['id']} ({t['alerta']})" for _, t in con_alerta.iterrows())
                     if len(con_alerta) else "Ningún tren tiene alertas de velocidad o temperatura.")

    elif respuesta is None and ("estado" in p or "resumen" in p or "puntual" in p):
        a_tiempo = int((datos["retraso_min"] <= UMBRAL_RETRASO).sum())
        respuesta = (f"Resumen de la red: {len(datos)} trenes, {a_tiempo} a tiempo, "
                     f"{int(datos['anomalia'].sum())} con retraso anómalo. "
                     f"Retraso medio: {datos['retraso_min'].mean():.1f} min.")

    # Pregunta por una ciudad que aparece en las rutas
    if respuesta is None:
        for _, t in datos.iterrows():
            for ciudad in t["ruta"].split(" - "):
                if len(ciudad) > 3 and normalizar(ciudad.split()[0]) in p:
                    trenes = datos[datos["ruta"].apply(lambda r: normalizar(ciudad.split()[0]) in normalizar(r))]
                    respuesta = f"Trenes de {ciudad.split()[0]}: {_lista(trenes)}."
                    break
            if respuesta:
                break

    if respuesta is None and protocolo:
        return protocolo

    if respuesta is None and any(w in p for w in PALABRAS_TEMA):
        respuesta = f"Hay {len(datos)} trenes en el panel: {_lista(datos)}."

    if respuesta is None:
        # Guardrail 2: solo responde sobre la red ferroviaria
        return (f"{GUARDRAIL} solo puedo responder sobre trenes, retrasos, "
                "incidencias y protocolos de la red ferroviaria.")

    if protocolo:
        respuesta += f"\n\n{protocolo}"
    return respuesta
