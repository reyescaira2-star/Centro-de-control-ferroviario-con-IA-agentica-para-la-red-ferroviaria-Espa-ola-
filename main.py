from datos.datos import cargar_trenes
from agentes.agentes import analizar_trenes
from monitorizacion.monitorizacion import revisar_tren

print("Centro de control ferroviario")
print("Red Ferroviaria Española")
print("Estado: Activo")

df = cargar_trenes()
df = analizar_trenes(df)

print(df)
print("Monitorización: OK")
