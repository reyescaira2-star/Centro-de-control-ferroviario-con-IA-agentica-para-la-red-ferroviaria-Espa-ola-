import os
import sys
import time

# Permite importar datos/, agentes/, rag/ y monitorizacion/ aunque la app
# se ejecute desde la carpeta ui/ (streamlit run ui/app.py)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
from datos.datos import cargar_trenes
from agentes.agente import analizar_trenes, responder, GUARDRAIL
from monitorizacion.monitorizacion import revisar_todos, metricas_sistema
from rag.rag import protocolos

st.set_page_config(page_title="Centro de control ferroviario", page_icon="🚆", layout="wide")

st.title("Centro de control ferroviario")
st.subheader("Monitoreo de trenes en tiempo real")
st.caption("Red Ferroviaria Española · Caira Reyes Patiño · Datos de ejemplo (no son datos reales de Renfe ni Adif)")

# ---- Estado de la sesión ----
if "simular" not in st.session_state:
    st.session_state.simular = False
if "mensajes" not in st.session_state:
    st.session_state.mensajes = [{"rol": "assistant", "texto": "Hola, soy el agente del centro de control. Pregúntame por retrasos, anomalías, un tren (por ejemplo AVE-102), una ciudad o un protocolo."}]
if "consultas" not in st.session_state:
    st.session_state.consultas = 0
    st.session_state.bloqueadas = 0
    st.session_state.tiempos = []

# ---- Barra lateral ----
with st.sidebar:
    st.header("Controles")
    if st.button("Simular nueva lectura"):
        st.session_state.simular = True
        st.session_state.datos = None
    if st.button("Volver a los datos originales"):
        st.session_state.simular = False
        st.session_state.datos = None

    st.header("Protocolos (RAG)")
    for nombre, texto in protocolos.items():
        with st.expander(nombre.capitalize()):
            st.write(texto)

# ---- Datos y análisis ----
if st.session_state.get("datos") is None:
    df = cargar_trenes(simular=st.session_state.simular)
    df = analizar_trenes(df)
    df = revisar_todos(df)
    st.session_state.datos = df
df = st.session_state.datos
metricas = metricas_sistema(df)

# ---- Panel de estado ----
st.markdown("### Panel de estado")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Trenes", metricas["trenes"])
c2.metric("Puntualidad", f"{metricas['puntualidad_%']} %")
c3.metric("Retraso medio", f"{metricas['retraso_medio_min']} min")
c4.metric("Retrasos anómalos", metricas["anomalias"])
c5.metric("Alertas técnicas", metricas["alertas"])

anomalos = df[df["anomalia"]]
for _, t in anomalos.iterrows():
    st.error(f"Retraso anómalo: {t['id']} ({t['ruta']}) lleva {t['retraso_min']} min de retraso.")
for _, t in df[df["alerta"] != "Todo normal"].iterrows():
    st.warning(f"{t['id']}: {t['alerta']} (velocidad {t['velocidad_kmh']} km/h, temperatura {t['temperatura_c']} °C)")

columnas = ["id", "tipo", "ruta", "hora_salida", "retraso_min", "estado", "nivel_retraso", "anomalia", "alerta"]
st.dataframe(df[columnas], hide_index=True)
st.bar_chart(df.set_index("id")["retraso_min"])

# ---- Chat con el agente ----
st.markdown("### Chat con el agente")
for m in st.session_state.mensajes:
    with st.chat_message(m["rol"]):
        st.write(m["texto"])

pregunta = st.chat_input("Escribe tu pregunta sobre los trenes")
if pregunta:
    inicio = time.time()
    respuesta = responder(pregunta, df)
    st.session_state.tiempos.append((time.time() - inicio) * 1000)
    st.session_state.consultas += 1
    if respuesta.startswith(GUARDRAIL):
        st.session_state.bloqueadas += 1
    st.session_state.mensajes.append({"rol": "user", "texto": pregunta})
    st.session_state.mensajes.append({"rol": "assistant", "texto": respuesta})
    st.rerun()

# ---- Métricas del sistema ----
st.markdown("### Métricas del sistema")
m1, m2, m3 = st.columns(3)
m1.metric("Consultas al agente", st.session_state.consultas)
m2.metric("Bloqueadas por guardrail", st.session_state.bloqueadas)
tiempo = sum(st.session_state.tiempos) / len(st.session_state.tiempos) if st.session_state.tiempos else 0
m3.metric("Tiempo medio de respuesta", f"{tiempo:.1f} ms")
