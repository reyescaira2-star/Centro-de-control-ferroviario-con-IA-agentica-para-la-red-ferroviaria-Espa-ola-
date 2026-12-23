from datos.datos import cargar_trenes
from agentes.agente import analizar_trenes, responder, GUARDRAIL
from monitorizacion.monitorizacion import revisar_todos


def datos_analizados():
    return revisar_todos(analizar_trenes(cargar_trenes()))


def test_detecta_los_retrasos_anomalos():
    df = datos_analizados()
    anomalos = set(df[df["anomalia"]]["id"])
    assert anomalos == {"AVE-102", "AVE-104", "ALVIA-202"}


def test_niveles_de_retraso():
    df = datos_analizados().set_index("id")
    assert df.loc["AVE-103", "nivel_retraso"] == "Normal"
    assert df.loc["AVE-105", "nivel_retraso"] == "Leve"
    assert df.loc["AVE-104", "nivel_retraso"] == "Grave"


def test_responde_por_un_tren():
    respuesta = responder("¿Cómo va el AVE-102?", datos_analizados())
    assert "AVE-102" in respuesta and "25 min" in respuesta


def test_guardrail_fuera_de_tema():
    assert responder("receta de pizza", datos_analizados()).startswith(GUARDRAIL)


def test_guardrail_no_ejecuta_acciones():
    assert responder("detener el AVE-104", datos_analizados()).startswith(GUARDRAIL)


def test_guardrail_pregunta_vacia_o_larga():
    df = datos_analizados()
    assert responder("   ", df).startswith(GUARDRAIL)
    assert responder("tren " * 100, df).startswith(GUARDRAIL)
