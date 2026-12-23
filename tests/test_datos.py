import pandas as pd
from datos.datos import cargar_trenes, limpiar_datos


def test_carga_el_csv_sin_duplicados():
    df = cargar_trenes()
    assert len(df) == 11
    assert df["id"].is_unique


def test_limpieza_corrige_vacios_y_negativos():
    sucio = pd.DataFrame([
        {"id": "T1", "retraso_min": None, "estado": None, "velocidad_kmh": 100, "temperatura_c": 50},
        {"id": "T2", "retraso_min": -3, "estado": "A tiempo", "velocidad_kmh": 100, "temperatura_c": 50},
        {"id": "T2", "retraso_min": -3, "estado": "A tiempo", "velocidad_kmh": 100, "temperatura_c": 50},
    ])
    limpio = limpiar_datos(sucio)
    assert len(limpio) == 2
    assert list(limpio["retraso_min"]) == [0, 0]
    assert limpio.loc[0, "estado"] == "Sin dato"


def test_simular_no_da_retrasos_negativos():
    df = cargar_trenes(simular=True)
    assert (df["retraso_min"] >= 0).all()
