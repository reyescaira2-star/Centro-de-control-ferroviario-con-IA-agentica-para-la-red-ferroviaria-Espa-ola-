def responder(pregunta, datos):
    pregunta = pregunta.lower()
    if "retraso" in pregunta:
        retrasados = [d for d in datos if d["retraso"] > 0]
        if retrasados:
            lista = ", ".join([f"{d['tren']} ({d['retraso']} min)" for d in retrasados])
            return f"Hay {len(retrasados)} trenes con retraso en Madrid: {lista}"
        return "No hay trenes con retraso en este momento"
    elif "madrid" in pregunta or "tren" in pregunta:
        return "Los trenes de Madrid son: AVE, ALVIA y Cercanias."
    elif "protocolo" in pregunta:
        return "Si hay un retraso, sigue el protocolo RAG que aparece abajo."
    else:
        return "Solo puedo responder sobre trenes de Madrid, retrasos e incidencias. Guardrail activo."
