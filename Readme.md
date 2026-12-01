# Centro de Control Ferroviario con IA Agéntica
## Caira Reyes Patiño - Programación Avanzada y Entornos de IA

## ¿Qué hace?
Monitorea la red ferroviaria española, detecta retrasos anómalos y permite consultar en lenguaje natural.

## Estructura
- datos/ = lectura y limpieza de datos de Madrid
- agentes/ = agente que analiza retrasos con guardrails
- rag/ = base de conocimiento con protocolos
- ui/ = pantalla con panel de estado y chat
- monitorizacion/ = métricas del sistema

## Cómo usarlo
pip install -r requirements.txt
streamlit run ui/app.py
