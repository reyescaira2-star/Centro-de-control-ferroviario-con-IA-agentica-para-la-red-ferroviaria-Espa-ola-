import streamlit as st
import pandas as pd
from datos.datos import cargar_trenes
from agentes.agentes import analizar_trenes
from monitorizacion.monitorizacion import revisar_tren

st.title("Centro de control ferroviario")
st.subheader("Monitoreo de trenes en tiempo real")

df = cargar_trenes()
df = analizar_trenes(df)

st.dataframe(df)

for _, tren in df.iterrows():
    revisar_tren(tren)
