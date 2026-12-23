# Base de conocimiento (RAG sencillo): protocolos de actuación.
# Recupera el protocolo que corresponde a la pregunta buscando palabras clave.
import unicodedata

protocolos = {
    "retraso": "Protocolo: 1) Avisar a pasajeros 2) Revisar causa 3) Ofrecer alternativa 4) Registrar en sistema",
    "incidencia": "Protocolo: 1) Detener tren si es grave 2) Avisar a control central 3) Evacuar si es necesario",
    "emergencia": "Protocolo: 1) Llamar a emergencias 2) Detener circulacion 3) Seguir instrucciones de seguridad",
    "anomalia": "Protocolo: 1) Confirmar el dato con el maquinista 2) Revisar trenes de la misma ruta 3) Avisar a pasajeros afectados 4) Registrar la anomalia",
    "temperatura": "Protocolo: 1) Reducir velocidad 2) Avisar a mantenimiento 3) Revisar el tren en la proxima estacion",
}

# Palabras que también llevan a cada protocolo (se revisan en este orden)
sinonimos = {
    "emergencia": ["emergencia", "accidente", "fuego", "herido", "evacuar"],
    "incidencia": ["incidencia", "averia", "problema", "fallo"],
    "anomalia": ["anomalia", "anomalo", "anomalos", "raro"],
    "temperatura": ["temperatura", "calor", "caliente"],
    "retraso": ["retraso", "retrasos", "retrasado", "tarde", "demora"],
}


def normalizar(texto):
    """Pasa a minúsculas y quita tildes (anomalía -> anomalia)."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def buscar_protocolo(pregunta):
    """Devuelve el texto del protocolo que coincide con la pregunta, o None."""
    p = normalizar(pregunta)
    for clave, palabras in sinonimos.items():
        for palabra in palabras:
            if palabra in p:
                return protocolos[clave]
    return None
