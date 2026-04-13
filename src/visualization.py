import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from models import session, TestData
import pandas as pd
import numpy as np

# Configuración de estilos
sns.set_style("whitegrid")

def get_data():
    """Obtiene todos los registros de la BD con sus deltas de tiempo."""
    records = session.query(TestData).order_by(TestData.id).all()
    deltas = [r.time_delta for r in records if r.time_delta is not None]
    data = {
        'time_delta': deltas
    }
    return pd.DataFrame(data)

def plot_exponential_distribution():
    """Gráfica única: Histograma con ajuste exponencial."""
    df = get_data()
    
    if len(df) < 2:
        print("No hay suficientes datos para graficar")
        return
    
    data = df['time_delta'].values
    
    # Ajustar distribución exponencial
    loc, scale = stats.expon.fit(data)
    
    # Crear figura
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Histograma
    ax.hist(data, bins=25, density=True, alpha=0.75, 
            color='#87CEEB', edgecolor='black', linewidth=1.2,
            label='Datos Observados')
    
    # Curva exponencial
    x = np.linspace(data.min(), data.max(), 300)
    y_exp = stats.expon.pdf(x, loc, scale)
    ax.plot(x, y_exp, 'b-', linewidth=3.5, label='Ajuste Exponencial')
    
    # Etiquetas con unidades
    ax.set_xlabel('Retraso entre Mensajes [segundos]', fontsize=13, fontweight='bold')
    ax.set_ylabel('Densidad de Probabilidad Normalizada [1/segundos]', fontsize=13, fontweight='bold')
    ax.set_title('Histograma y Curva de Densidad del Mejor Modelo de Probabilidad', 
                 fontsize=15, fontweight='bold', pad=20)
    
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(fontsize=11, loc='upper right', framealpha=0.95)
    
    plt.tight_layout()
    plt.savefig('time_delta_exponential_fit.png', dpi=300, bbox_inches='tight')
    print("Gráfica guardada como 'time_delta_exponential_fit.png'")
    plt.show()

if __name__ == "__main__":
    print("Generando gráfica de distribución exponencial...")
    print("\n MODELO DE DISTRIBUCIÓN: EXPONENCIAL")
    print("\n Función de Densidad de Probabilidad (PDF):")
    print("f(x) = λ e^(-λx),  para x ≥ 0")
    print("\n Donde:")
    print("  • λ (lambda) es la tasa de eventos")
    print("  • x es el tiempo entre mensajes en segundos")
    print("  • e es la constante de Euler (≈ 2.71828)\n")
    plot_exponential_distribution()
    print("¡Proceso completado!")