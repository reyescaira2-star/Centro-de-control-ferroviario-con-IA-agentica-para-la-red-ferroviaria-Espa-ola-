protocolos = {
    "retraso": "Protocolo: 1) Avisar a pasajeros 2) Revisar causa 3) Ofrecer alternativa 4) Registrar en sistema",
    "incidencia": "Protocolo: 1) Detener tren si es grave 2) Avisar a control central 3) Evacuar si es necesario",
    "emergencia": "Protocolo: 1) Llamar a emergencias 2) Detener circulacion 3) Seguir instrucciones de seguridad",
}

def buscar_protocolo(pregunta):
    p = pregunta.lower()
    for clave, texto in protocolos.items():
        if clave in p:
            return texto
    return None
