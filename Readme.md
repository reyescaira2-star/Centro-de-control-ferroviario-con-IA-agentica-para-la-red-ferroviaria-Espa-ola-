# Centro de Control Ferroviario con IA Agéntica
## Caira Reyes Patiño - Programación Avanzada y Entornos de IA

## ¿Qué hace?
Monitorea la red ferroviaria española, detecta retrasos anómalos y permite consultar en lenguaje natural.

> Los trenes del proyecto son **datos de ejemplo** con rutas de Madrid. No son datos reales de Renfe ni de Adif.

## Estructura
- datos/ = lectura y limpieza de datos de Madrid (`trenes_ejemplo.csv`: quita duplicados, rellena vacíos y corrige retrasos negativos)
- agentes/ = agente que analiza retrasos con guardrails (umbral de 15 min y puntuación z para detectar anomalías; responde preguntas)
- rag/ = base de conocimiento con protocolos (recupera el protocolo según las palabras de la pregunta)
- ui/ = pantalla con panel de estado y chat
- monitorizacion/ = alertas de velocidad y temperatura, y métricas del sistema

## Guardrails del agente
- Solo responde sobre trenes, retrasos, incidencias y protocolos.
- No ejecuta acciones sobre la red (detener, cancelar, borrar): solo informa y recomienda.
- Rechaza preguntas vacías o de más de 300 caracteres.

## Cómo usarlo
```
pip install -r requirements.txt
streamlit run ui/app.py
```
Versión de consola: `python main.py`

## Ejemplos de preguntas para el chat
- ¿Qué trenes tienen retraso?
- ¿Hay retrasos anómalos?
- ¿Cómo va el AVE-102?
- Trenes de Sevilla
- ¿Qué hago en una emergencia?
