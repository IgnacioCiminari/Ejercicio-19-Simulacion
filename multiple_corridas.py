"""
Ejecutor de múltiples corridas de simulación con análisis comparativo.
Permite probar escenarios y ver cómo varían las métricas.
"""

from src.restaurante.core import Simulacion
from config import describe_config, TIEMPO_LIMITE_MINUTOS
import csv
import statistics


def ejecutar_multiple_corridas(cantidad_corridas=3, seed_inicial=42):
    """
    Ejecuta múltiples corridas de simulación y compara resultados.
    
    Args:
        cantidad_corridas: Cantidad de corridas a ejecutar.
        seed_inicial: Seed inicial para RNG.
    """
    print(f"\nEjecutando {cantidad_corridas} corridas de simulación...")
    print("=" * 70)
    
    resultados = []
    
    for i in range(cantidad_corridas):
        print(f"\nCorrida {i + 1}/{cantidad_corridas}...", end=" ", flush=True)
        
        sim = Simulacion(tiempo_limite=TIEMPO_LIMITE_MINUTOS, seed=seed_inicial + i)
        sim.simular()
        sim.stats.tiempo_total_simulacion = sim.clock
        
        metricas = sim.stats.calcular_metricas(sim.clock)
        resultados.append(metricas)
        
        print(f"✓ (Atendidos: {metricas['grupos_atendidos']}, "
              f"Rechazados: {metricas['grupos_rechazados']})")
    
    # Análisis comparativo
    print("\n" + "=" * 70)
    print("ANÁLISIS COMPARATIVO".center(70))
    print("=" * 70)
    
    print(f"\nGRUPOS:")
    print(f"  Total por corrida:")
    totales = [r['total_grupos'] for r in resultados]
    print(f"    Promedio: {statistics.mean(totales):.1f}")
    print(f"    Min: {min(totales)}, Max: {max(totales)}")
    
    print(f"\n  Atendidos por corrida:")
    atendidos = [r['grupos_atendidos'] for r in resultados]
    print(f"    Promedio: {statistics.mean(atendidos):.1f}")
    print(f"    Min: {min(atendidos)}, Max: {max(atendidos)}")
    
    print(f"\n  Rechazados por corrida:")
    rechazados = [r['grupos_rechazados'] for r in resultados]
    print(f"    Promedio: {statistics.mean(rechazados):.1f}")
    print(f"    Min: {min(rechazados)}, Max: {max(rechazados)}")
    
    porcentajes_rechazo = [r['porcentaje_rechazo'] for r in resultados]
    print(f"  % Rechazo promedio: {statistics.mean(porcentajes_rechazo):.2f}%")
    
    print(f"\nTIEMPOS DE ESPERA (minutos):")
    print(f"  Mesa - Promedio:")
    esperas_mesa = [r['tiempo_promedio_espera_mesa'] for r in resultados]
    print(f"    Promedio de promedios: {statistics.mean(esperas_mesa):.2f}")
    
    print(f"  Comida - Promedio:")
    esperas_comida = [r['tiempo_promedio_espera_comida'] for r in resultados]
    print(f"    Promedio de promedios: {statistics.mean(esperas_comida):.2f}")
    print(f"    Desviación estándar: {statistics.stdev(esperas_comida) if len(esperas_comida) > 1 else 0:.2f}")
    
    print(f"\nTIEMPO TOTAL EN SISTEMA (minutos):")
    tiempos_totales = [r['tiempo_promedio_total'] for r in resultados]
    print(f"  Promedio de promedios: {statistics.mean(tiempos_totales):.2f}")
    print(f"  Desviación estándar: {statistics.stdev(tiempos_totales) if len(tiempos_totales) > 1 else 0:.2f}")
    
    print("\n" + "=" * 70 + "\n")
    
    return resultados


def main():
    """Punto de entrada."""
    describe_config()
    resultados = ejecutar_multiple_corridas(cantidad_corridas=5)


if __name__ == "__main__":
    main()