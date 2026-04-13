# Datos Recopilados

## Descripción Cualitativa

Los datos fueron recopilados de un broker MQTT público durante más de 3 horas continuas. Cada mensaje recibido contiene información del usuario (ID, nombre, apellido) y un timestamp preciso en formato ISO 8601. El procesamiento de estos datos se realizó en tiempo real mediante un cliente Python que se suscribió al tópico especificado.

### Estructura de la Base de Datos

La base de datos `test.db` almacena los datos en la tabla `test_data` con la siguiente estructura:

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `id` | Integer (PK) | Identificador único autoincrementado |
| `user_id` | String | ID del usuario desde el mensaje MQTT |
| `first_name` | String | Nombre del usuario |
| `last_name` | String | Apellido del usuario |
| `timestamp` | DateTime | Marca de tiempo del evento |
| `time_delta` | Float | Diferencia de tiempo respecto al evento anterior (segundos) |

### Cantidad de Datos

El conjunto de datos contiene **631 registros** de tiempos de retraso, proporcionando una muestra estadísticamente significativa para el análisis probabilístico.

## Estadística Descriptiva

A partir de los datos recopilados, se calcularon las siguientes métricas descriptivas de los tiempos de retraso (`time_delta`):

| Métrica | Valor | Unidad |
|---------|-------|--------|
| Media | 22.7212 | segundos |
| Desviación Estándar | 23.2716 | segundos |
| Varianza | 541.5685 | segundos² |
| Mínimo | 0.0044 | segundos |
| Máximo | 169.6569 | segundos |
| Mediana | 14.9805 | segundos |
| Asimetría (Skewness) | 2.0174 | adimensional |
| Curtosis | 5.6966 | adimensional |

### Interpretación de las Métricas

- **Media (22.72 s)**: Los eventos llegan en promedio cada 22.72 segundos
- **Desviación Estándar (23.27 s)**: La variabilidad es casi igual a la media, característica de distribuciones exponenciales
- **Asimetría (2.02)**: Valor cercano a 2 (teórico para exponencial), indicando concentración en valores pequeños
- **Curtosis (5.70)**: Próximo a 6 (teórico para exponencial), confirmando colas pesadas
- **Rango**: Desde 4.4 milisegundos hasta 169.6 segundos

## Visualización de Datos

El histograma que se presenta a continuación muestra la distribución empírica de los tiempos de retraso entre mensajes consecutivos:

![Histograma y Curva de Densidad del Mejor Modelo de Probabilidad](images/time_delta_exponential_fit.png)

### Observaciones del Histograma

- La distribución presenta una fuerte concentración de valores en tiempos pequeños (cercanos a 0 segundos)
- La densidad de probabilidad disminuye exponencialmente conforme aumenta el tiempo de retraso
- Existen pocos eventos con tiempos de retraso muy grandes, formando la "cola" característica
- No se observa simetría en la distribución, indicando asimetría positiva pronunciada
- El patrón sugiere un proceso de llegada de eventos con tasas variables o condiciones aleatorias

## Implicaciones

Esta distribución es característica de procesos donde los eventos ocurren de manera independiente con cierta tasa promedio, típico en sistemas de comunicación, flujo de tráfico de red, o sistemas de colas.

---

## Implementación Técnica

### `models.py` - Definición de la Base de Datos

Este archivo define el esquema de la base de datos utilizando SQLAlchemy ORM:

```python
class TestData(Base):
    """Tabla para almacenar datos con timestamp y diferencia de tiempo."""
    __tablename__ = "test_data"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    time_delta = Column(Float, nullable=True)
```

**Funcionalidad**:
- Define la estructura de almacenamiento de datos
- Crea automáticamente la tabla `test_data` en SQLite
- Permite insertar, consultar y manipular registros de forma orientada a objetos

### `client.py` - Recopilación de Datos en Tiempo Real

Este archivo implementa el cliente MQTT que se suscribe al broker y procesa mensajes:

```python
def on_message(client, userdata, msg):
    # Decodifica el mensaje JSON
    data = json.loads(msg.payload.decode("utf-8"))
    
    # Calcula la diferencia de tiempo con el evento anterior
    current_timestamp = datetime.fromisoformat(data["timestamp"])
    last_record = session.query(TestData).order_by(desc(TestData.id)).first()
    
    if last_record:
        time_delta = (current_timestamp - last_record.timestamp).total_seconds()
    
    # Almacena en la base de datos
    record = TestData(
        user_id=data["id"],
        first_name=data["first_name"],
        last_name=data["last_name"],
        timestamp=current_timestamp,
        time_delta=time_delta
    )
    session.add(record)
    session.commit()
```

**Funcionalidad**:
- Se conecta al broker MQTT usando credenciales configuradas
- Recibe mensajes en tiempo real
- Calcula automáticamente la diferencia de tiempo con el evento anterior
- Almacena cada evento en la base de datos
- Maneja reintentos y desconexiones automáticas

### `calcular.py` - Análisis Estadístico

Este script calcula todos los momentos estadísticos de los datos recopilados:

```python
def calcular_momentos():
    deltas = np.array([r.time_delta for r in records if r.time_delta is not None])
    
    media = np.mean(deltas)
    varianza = np.var(deltas, ddof=1)
    desv_std = np.std(deltas, ddof=1)
    asimetria = stats.skew(deltas)
    curtosis = stats.kurtosis(deltas)
    
    # Ajustar parámetros exponenciales
    loc, scale = stats.expon.fit(deltas)
```

**Funcionalidad**:
- Extrae los tiempos de retraso de la base de datos
- Calcula media, varianza, desviación estándar, asimetría y curtosis
- Estima los parámetros de la distribución exponencial
- Proporciona valores listos para incluir en la documentación

### `visualization.py` - Generación de Gráficas

Este archivo crea la visualización del histograma con el ajuste exponencial:

```python
def plot_exponential_distribution():
    # Obtiene datos de la BD
    df = get_data()
    data = df['time_delta'].values
    
    # Ajusta la distribución exponencial
    loc, scale = stats.expon.fit(data)
    
    # Crea el histograma
    ax.hist(data, bins=25, density=True, alpha=0.75, color='#87CEEB')
    
    # Superpone la curva teórica
    x = np.linspace(data.min(), data.max(), 300)
    y_exp = stats.expon.pdf(x, loc, scale)
    ax.plot(x, y_exp, 'b-', linewidth=3.5)
```

**Funcionalidad**:
- Lee los datos de la base de datos
- Crea un histograma con 25 bins
- Calcula y grafica la curva de densidad de probabilidad exponencial
- Guarda la figura en alta resolución (300 DPI)
- Proporciona una visualización clara del ajuste del modelo