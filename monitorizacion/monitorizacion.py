def revisar_tren(velocidad, temperatura):
    alertas = []
    if velocidad > 120:
        alertas.append("Velocidad alta")
    if temperatura > 80:
        alertas.append("Temperatura alta")
    if not alertas:
        return "Todo normal"
    return "ALERTA: " + ", ".join(alertas)
