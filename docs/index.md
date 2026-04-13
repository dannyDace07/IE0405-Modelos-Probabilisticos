# Modelado Probabilístico de Tiempos de Retraso en MQTT

**Universidad de Costa Rica** | Escuela de Ingeniería Eléctrica <br>
*IE0405 - Modelos Probabilísticos de Señales y Sistemas* <br>
Profesores: Fabián Abarca Calderón y Sebastián Ramírez Sandí <br>
Asistente: Darío Guzmán Carranza <br>
Segundo ciclo de 2025

## Grupo 1

- Danny Gutiérrez Campos, C33566, Grupo 1

### Resumen

Este proyecto implementa un pipeline completo de ciencia de datos para analizar patrones temporales de eventos en sistemas distribuidos. Se recopilaron datos en tiempo real desde un broker MQTT durante más de 3 horas, almacenándolos en una base de datos relacional SQLite. El análisis estadístico reveló que los tiempos de retraso entre eventos consecutivos siguen una distribución exponencial, consistente con un proceso de Poisson. Este modelo permite predecir comportamientos futuros del sistema, detectar anomalías y optimizar la capacidad de procesamiento. El proyecto demuestra la aplicación práctica de conceptos de probabilidad, análisis de datos y programación en sistemas de comunicación en tiempo real.

### Secciones

<div class="grid cards" markdown>

-   :material-lightbulb-on:{ .lg .middle } __Problema__

    ---

    Descripción del problema a resolver y su contexto técnico.

    [:octicons-arrow-right-24: Ver problema](problema.md)

-   :material-database-import:{ .lg .middle } __Datos__

    ---

    Descripción cualitativa, estadística descriptiva y gráficos de los datos obtenidos.

    [:octicons-arrow-right-24: Ver datos](datos.md)

-   :material-chart-bell-curve:{ .lg .middle } __Modelos__

    ---

    Ajustes de los modelos de probabilidad y sus parámetros para los datos.

    [:octicons-arrow-right-24: Ver modelos](modelos.md)

-   :material-database-search:{ .lg .middle } __Análisis__

    ---

    Resultados e interpretación de la solución al problema planteado.

    [:octicons-arrow-right-24: Ver análisis](analisis.md)

-   :material-list-box:{ .lg .middle } __Conclusiones__

    ---

    Conclusiones del trabajo realizado y recomendaciones futuras.

    [:octicons-arrow-right-24: Ver conclusiones](conclusiones.md)

</div>

## Descripción Técnica

El proyecto utilizó las siguientes herramientas y tecnologías:

- **Lenguaje**: Python 3.x
- **Recopilación de datos**: Cliente MQTT con paho-mqtt
- **Base de datos**: SQLite3 con SQLAlchemy ORM
- **Análisis estadístico**: SciPy Stats, Pandas, NumPy
- **Visualización**: Matplotlib, Seaborn
- **Documentación**: MkDocs con Material theme

## Objetivos Alcanzados

✓ Implementación de cliente MQTT en tiempo real  
✓ Recopilación de más de 3 horas de datos continuos  
✓ Almacenamiento estructurado en base de datos relacional  
✓ Análisis exploratorio de datos con estadística descriptiva  
✓ Modelado probabilístico con distribución exponencial  
✓ Validación visual del ajuste del modelo  
✓ Cálculo de momentos: media, varianza, asimetría y curtosis  
✓ Documentación profesional del proyecto  

## Acceso al Repositorio

El código fuente completo, incluyendo scripts de recopilación, análisis y visualización, está disponible en el repositorio del proyecto en GitHub.