from rag.rag import buscar_protocolo, protocolos


def test_encuentra_protocolo_con_tildes_y_sinonimos():
    assert buscar_protocolo("¿Qué hago con una anomalía?") == protocolos["anomalia"]
    assert buscar_protocolo("Hubo un accidente") == protocolos["emergencia"]
    assert buscar_protocolo("el tren va tarde") == protocolos["retraso"]


def test_sin_protocolo():
    assert buscar_protocolo("hola") is None
