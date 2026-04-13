# Problema a Resolver

## Descripción del Problema

El objetivo de este proyecto es implementar un pipeline completo de recopilación, almacenamiento y análisis estadístico de datos provenientes de un broker MQTT (Message Queuing Telemetry Transport). Específicamente, se requiere:

1. **Recopilar datos en tiempo real** desde un tópico MQTT durante un período de al menos 3 horas continuas
2. **Almacenar los datos** en una base de datos relacional (SQLite) de manera estructurada
3. **Calcular las diferencias temporales** entre eventos consecutivos (time deltas)
4. **Modelar la distribución probabilística** de estos tiempos de retraso
5. **Visualizar** el ajuste del modelo a los datos reales

## Contexto Técnico

El broker MQTT utilizado es accesible en `tcp://mqtt.simovi.org:1883` con credenciales de prueba. Los mensajes recibidos contienen información de usuarios con timestamps, y el análisis se enfoca en estudiar el patrón temporal de llegada de estos eventos.

## Pregunta de Investigación

¿Cuál es la distribución probabilística que mejor describe los tiempos de retraso entre eventos consecutivos recibidos a través de un tópico MQTT, y cuáles son sus parámetros?

Esta pregunta es relevante porque entender los patrones temporales de eventos en sistemas distribuidos es fundamental para:
- Optimizar capacidad de procesamiento
- Predecir comportamientos futuros
- Diseñar sistemas de colas eficientes
- Detectar anomalías en el flujo de datos