import pandas as pd
import numpy as np
from scipy import stats
from models import session, TestData

def calcular_momentos():
    """Calcula todos los momentos estadísticos de los time_delta."""
    
    # Obtener datos de la BD
    records = session.query(TestData).order_by(TestData.id).all()
    deltas = np.array([r.time_delta for r in records if r.time_delta is not None])
    
    if len(deltas) < 2:
        print("No hay suficientes datos")
        return
    
    # Calcular momentos
    media = np.mean(deltas)
    varianza = np.var(deltas, ddof=1)  # ddof=1 para muestra
    desv_std = np.std(deltas, ddof=1)
    minimo = np.min(deltas)
    maximo = np.max(deltas)
    mediana = np.median(deltas)
    asimetria = stats.skew(deltas)
    curtosis = stats.kurtosis(deltas)
    
    # Imprimir resultados
    print("\n" + "="*60)
    print("ESTADÍSTICA DESCRIPTIVA - TIEMPOS DE RETRASO")
    print("="*60)
    print(f"\n Medidas de Tendencia Central:")
    print(f"   Media:           {media:.4f} segundos")
    print(f"   Mediana:         {mediana:.4f} segundos")
    print(f"   Mínimo:          {minimo:.4f} segundos")
    print(f"   Máximo:          {maximo:.4f} segundos")
    
    print(f"\n Medidas de Dispersión:")
    print(f"   Varianza:        {varianza:.4f} segundos²")
    print(f"   Desv. Estándar:  {desv_std:.4f} segundos")
    
    print(f"\n Medidas de Forma:")
    print(f"   Asimetría:       {asimetria:.4f}")
    print(f"   Curtosis:        {curtosis:.4f}")
    
    print(f"\n Información de la Muestra:")
    print(f"   Cantidad de datos: {len(deltas)}")
    print("="*60 + "\n")
    
    # Ajustar distribución exponencial
    loc, scale = stats.expon.fit(deltas)
    print("PARÁMETROS DEL MODELO EXPONENCIAL:")
    print("="*60)
    print(f"   Parámetro de localización (loc): {loc:.6f}")
    print(f"   Parámetro de escala (scale):     {scale:.6f}")
    print(f"   Tasa λ (lambda):                 {1/scale:.6f} s⁻¹")
    print(f"   Tiempo promedio teórico (1/λ):  {scale:.4f} segundos")
    print("="*60 + "\n")
    
    # Crear tabla para documentación
    tabla = {
        'Métrica': ['Media', 'Desv. Estándar', 'Varianza', 'Mínimo', 
                    'Máximo', 'Mediana', 'Asimetría', 'Curtosis', 'Cantidad datos'],
        'Valor': [f'{media:.4f}', f'{desv_std:.4f}', f'{varianza:.4f}', 
                  f'{minimo:.4f}', f'{maximo:.4f}', f'{mediana:.4f}', 
                  f'{asimetria:.4f}', f'{curtosis:.4f}', str(len(deltas))],
        'Unidad': ['segundos', 'segundos', 'segundos²', 'segundos', 
                   'segundos', 'segundos', 'adimensional', 'adimensional', '-']
    }
    
    df_tabla = pd.DataFrame(tabla)
    print("TABLA PARA DOCUMENTACIÓN:")
    print(df_tabla.to_string(index=False))
    print("\n")
    
    return {
        'media': media,
        'desv_std': desv_std,
        'varianza': varianza,
        'minimo': minimo,
        'maximo': maximo,
        'mediana': mediana,
        'asimetria': asimetria,
        'curtosis': curtosis,
        'cantidad': len(deltas),
        'lambda': 1/scale,
        'scale': scale
    }

if __name__ == "__main__":
    calcular_momentos()