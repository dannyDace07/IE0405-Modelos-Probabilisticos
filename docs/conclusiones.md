# Conclusiones

## Hallazgos Principales

Este proyecto ha demostrado exitosamente la implementación de un pipeline completo de ciencia de datos, desde la recopilación de datos en tiempo real hasta su modelado estadístico. Los hallazgos principales son:

1. **Distribución Exponencial Confirmada**: Los tiempos de retraso entre 631 eventos consecutivos en el broker MQTT siguen una distribución exponencial con excelente ajuste (error < 6% en todos los momentos).

2. **Proceso de Poisson Validado**: Los datos son consistentes con un proceso de Poisson con tasa λ = 0.0440 s⁻¹, indicando que los eventos llegan de manera aleatoria e independiente con una tasa promedio constante de ~158 eventos/hora.

3. **Validación Empírica Rigurosa**: 
   - Media empírica (22.72 s) vs teórica (22.72 s): Error 0.02%
   - Asimetría empírica (2.02) vs teórica (2.00): Error 0.87%
   - Curtosis empírica (5.70) vs teórica (6.00): Error 5.07%

## Respuesta a la Pregunta de Investigación

La pregunta planteada fue: *¿Cuál es la distribución probabilística que mejor describe los tiempos de retraso entre eventos consecutivos?*

**Respuesta**: La distribución exponencial con parámetro $\lambda = 0.044020$ s⁻¹ es el modelo de mejor ajuste, con función de densidad:

$f(x; \lambda) = 0.044020 \cdot e^{-0.044020 \cdot x} \quad \text{para } x \geq 0$

Con parámetros estimados:
- **Localización**: 0.004399 segundos
- **Escala**: 22.716759 segundos
- **Tiempo promedio entre eventos**: 22.72 segundos

Esta distribución describe adecuadamente el fenómeno observado, permitiendo hacer predicciones sobre el comportamiento futuro del sistema MQTT.

## Metodología Empleada

El proyecto utilizó:

- **Recopilación**: Cliente MQTT en Python con paho-mqtt
- **Almacenamiento**: Base de datos SQLite con SQLAlchemy ORM
- **Análisis**: SciPy Stats para ajuste de distribuciones
- **Visualización**: Matplotlib y Seaborn para gráficas
- **Documentación**: MkDocs con Material theme

## Logros de Aprendizaje

A través de este proyecto se alcanzaron competencias en:

1. Programación orientada a eventos con MQTT
2. Diseño e implementación de bases de datos relacionales
3. Análisis exploratorio de datos (EDA)
4. Modelado de distribuciones probabilísticas
5. Validación estadística de modelos
6. Visualización profesional de resultados
7. Documentación técnica de proyectos
8. Buenas prácticas en desarrollo de software

## Recomendaciones para Trabajo Futuro

Se sugieren las siguientes líneas de continuación:

1. **Análisis Temporal**: Estudiar si la tasa $\lambda$ varía a lo largo del tiempo (non-estacionariedad)
2. **Detectores de Anomalías**: Implementar alertas automáticas cuando los tiempos desviarse significativamente del modelo
3. **Datos Multidimensionales**: Extender el análisis a otras variables del sistema (carga, latencia, etc.)
4. **Comparación de Distribuciones**: Evaluación rigurosa usando tests de bondad de ajuste (Kolmogorov-Smirnov, Anderson-Darling)
5. **Escalabilidad**: Replantear la arquitectura para procesar volúmenes de datos significativamente mayores
6. **Visualizaciones Interactivas**: Crear dashboards en tiempo real con Plotly o Dash

## Reflexiones Finales

Este proyecto ilustra la importancia de comprender los fundamentos estadísticos detrás de los sistemas que desarrollamos. Aunque MQTT es un protocolo relativamente simple, los patrones emergentes en sus tiempos de llegada revelan propiedades matemáticas profundas que pueden ser aprovechadas para mejorar el rendimiento y confiabilidad del sistema.

La combinación de programación, estadística e ingeniería de datos proporciona herramientas poderosas para transformar datos brutos en decisiones informadas y sistemas más eficientes.

## Evaluación Docente

![Evaluación del Profesor Fabian Abarca](images/Evaluacion.jpeg)