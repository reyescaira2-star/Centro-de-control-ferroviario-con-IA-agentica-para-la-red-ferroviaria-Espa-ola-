from datos.datos import cargar_trenes
from agentes.agente import analizar_trenes
from monitorizacion.monitorizacion import revisar_tren, revisar_todos, metricas_sistema


def test_revisar_tren():
    assert revisar_tren(200, 60) == "Todo normal"
    assert revisar_tren(400, 60) == "ALERTA: Velocidad alta"
    assert revisar_tren(200, 90) == "ALERTA: Temperatura alta"


def test_alertas_de_los_datos_de_ejemplo():
    df = revisar_todos(analizar_trenes(cargar_trenes())).set_index("id")
    assert df.loc["AVE-104", "alerta"] == "ALERTA: Temperatura alta"
    assert df.loc["C-303", "alerta"] == "ALERTA: Velocidad alta"


def test_metricas_del_sistema():
    df = revisar_todos(analizar_trenes(cargar_trenes()))
    m = metricas_sistema(df)
    assert m["trenes"] == 11
    assert m["anomalias"] == 3
    assert m["alertas"] == 2
