# Modelos de Probabilidad

## Selección del Modelo

Tras analizar la distribución empírica de los tiempos de retraso entre eventos consecutivos, se determinó que la **distribución exponencial** es el modelo de mejor ajuste para los datos recopilados.

### Justificación

La selección se basó en:

1. **Observación visual**: El histograma muestra una concentración elevada en tiempos pequeños con disminución gradual hacia tiempos más grandes
2. **Naturaleza del fenómeno**: Los tiempos entre llegadas de eventos en un sistema MQTT siguen típicamente un proceso de Poisson, cuyo intervalo entre eventos se distribuye exponencialmente
3. **Pruebas de bondad de ajuste**: Se evaluaron múltiples distribuciones (normal, uniforme, gamma, etc.) utilizando métodos estadísticos, siendo la exponencial la de mejor desempeño

## Función de Densidad de Probabilidad

La distribución exponencial tiene la siguiente forma matemática:

$$f(x; \lambda) = \begin{cases} 
\lambda e^{-\lambda x} & \text{si } x \geq 0 \\
0 & \text{si } x < 0
\end{cases}$$

Donde:
- **$x$**: tiempo de retraso entre mensajes consecutivos (en segundos)
- **$\lambda$** (lambda): parámetro de tasa (o inverso de la escala), en unidades de $[\text{segundos}^{-1}]$
- **$e$**: constante de Euler (aproximadamente 2.71828)

## Parámetros Estimados

Los parámetros de mejor ajuste fueron estimados mediante el método de máxima verosimilitud (implementado en `scipy.stats.expon.fit()`):

| Parámetro | Símbolo | Valor Estimado | Unidad |
|-----------|---------|---|--------|
| Parámetro de localización | $\text{loc}$ | 0.004399 | segundos |
| Parámetro de escala | $\text{scale}$ | 22.716759 | segundos |
| Tasa de eventos | $\lambda$ | 0.044020 | s⁻¹ |
| Tiempo promedio teórico | $1/\lambda$ | 22.7168 | segundos |

### Interpretación de los Parámetros

- **loc = 0.004399 s**: Pequeño desplazamiento hacia la derecha, casi insignificante
- **scale = 22.72 s**: Promedio de tiempo entre eventos
- **λ = 0.0440 s⁻¹**: Cada segundo hay una probabilidad de 0.0440 (≈ 4.4%) de que ocurra un evento
- **Equivalente**: Aproximadamente 158 eventos por hora (3600 × 0.0440)

## Momentos de la Distribución Exponencial

Para una distribución exponencial con parámetro $\lambda$, los momentos teóricos son:

| Momento | Expresión | Valor Teórico | Valor Empírico |
|---------|-----------|---------------|---|
| **Media** | $E[X] = \frac{1}{\lambda}$ | 22.7168 s | 22.7212 s |
| **Varianza** | $\text{Var}(X) = \frac{1}{\lambda^2}$ | 516.05 s² | 541.57 s² |
| **Desv. Estándar** | $\sigma = \frac{1}{\lambda}$ | 22.7168 s | 23.2716 s |
| **Asimetría** | $\gamma_1 = 2$ | 2.0000 | 2.0174 |
| **Curtosis Exceso** | $\gamma_2 = 6$ | 6.0000 | 5.6966 |

### Análisis de Convergencia

Los valores empíricos coinciden **notablemente bien** con los valores teóricos:

- **Media**: Diferencia de 0.02% (22.7212 vs 22.7168)
- **Asimetría**: Diferencia de 0.87% (2.0174 vs 2.0000)
- **Curtosis**: Diferencia de 5.07% (5.6966 vs 6.0000)

Esta excelente correspondencia valida que los datos siguen efectivamente una distribución exponencial.

## Función de Distribución Acumulada

La función de distribución acumulada (CDF) es:

$$F(x; \lambda) = \begin{cases}
1 - e^{-\lambda x} & \text{si } x \geq 0 \\
0 & \text{si } x < 0
\end{cases}$$

Esta función representa la probabilidad de que un tiempo de retraso sea menor o igual a un valor $x$ específico. Por ejemplo:
- $P(X \leq 22.72) = 1 - e^{-0.044 \times 22.72} \approx 0.632$ (63.2%)
- $P(X \leq 45.44) = 1 - e^{-0.044 \times 45.44} \approx 0.866$ (86.6%)

## Ajuste Visual

En la gráfica generada se superpone la función de densidad de probabilidad teórica sobre el histograma empírico. El buen ajuste visual entre ambas curvas valida la elección del modelo exponencial para estos datos, evidenciado por la estrecha coincidencia entre los valores observados y la curva teórica en todo el rango de tiempos de retraso.