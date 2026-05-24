"""
Ejecutor de escenarios: prueba diferentes configuraciones y compara resultados.
Útil para análisis de "qué pasaría si".
"""

from src.restaurante.core import Simulacion
from src.restaurante.core.estado import CANTIDAD_MESAS, INTERVALO_LLEGADAS, TIEMPOS_PREPARACION
import statistics


class EscenarioSimulacion:
    """Define y ejecuta un escenario de simulación con parámetros custom."""
    
    def __init__(self, nombre, tiempo_limite=480, cantidad_mesas=10, seed=42):
        """
        Inicializa un escenario.
        
        Args:
            nombre: Nombre descriptivo del escenario.
            tiempo_limite: Minutos a simular.
            cantidad_mesas: Cantidad de mesas.
            seed: Seed para RNG.
        """
        self.nombre = nombre
        self.tiempo_limite = tiempo_limite
        self.cantidad_mesas = cantidad_mesas
        self.seed = seed
    
    def ejecutar(self):
        """Ejecuta la simulación y retorna métricas."""
        sim = Simulacion(tiempo_limite=self.tiempo_limite, seed=self.seed)
        
        # Overrride cantidad de mesas si es diferente
        if self.cantidad_mesas != CANTIDAD_MESAS:
            from src.restaurante.entities import Mesa
            sim.mesas = [Mesa(i) for i in range(self.cantidad_mesas)]
        
        sim.simular()
        sim.stats.tiempo_total_simulacion = sim.clock
        return sim.stats.calcular_metricas(sim.clock)


def comparar_escenarios(escenarios):
    """
    Compara múltiples escenarios y muestra resultados lado a lado.
    
    Args:
        escenarios: Lista de objetos EscenarioSimulacion.
    """
    print("\n" + "=" * 100)
    print("COMPARACIÓN DE ESCENARIOS".center(100))
    print("=" * 100)
    
    resultados = {}
    
    for escenario in escenarios:
        print(f"\nEjecutando: {escenario.nombre}...", end=" ", flush=True)
        metricas = escenario.ejecutar()
        resultados[escenario.nombre] = metricas
        print("✓")
    
    # Tabla comparativa
    print("\n" + "-" * 100)
    print("RESULTADOS COMPARATIVOS".center(100))
    print("-" * 100)
    
    headers = ["Métrica", *[e.nombre for e in escenarios]]
    print(f"\n{'Métrica':<40} {' | '.join([f'{e.nombre:^20}' for e in escenarios])}")
    print("-" * 100)
    
    metricas_mostrar = [
        ('total_grupos', 'Total grupos'),
        ('grupos_atendidos', 'Atendidos'),
        ('grupos_rechazados', 'Rechazados'),
        ('porcentaje_rechazo', '% Rechazo'),
        ('tiempo_promedio_espera_mesa', 'Espera mesa (prom)'),
        ('tiempo_promedio_espera_comida', 'Espera comida (prom)'),
        ('tiempo_maximo_espera_comida', 'Espera comida (máx)'),
        ('tiempo_promedio_total', 'Tiempo total (prom)'),
    ]
    
    for key, label in metricas_mostrar:
        valores = [resultados[e.nombre].get(key, '-') for e in escenarios]
        valores_str = []
        for v in valores:
            if isinstance(v, float):
                valores_str.append(f"{v:>20.2f}")
            else:
                valores_str.append(f"{v:>20}")
        print(f"{label:<40} {' | '.join(valores_str)}")
    
    print("\n" + "=" * 100 + "\n")


def main():
    """Ejecuta análisis de escenarios."""
    
    escenarios = [
        EscenarioSimulacion("Base (10 mesas)", tiempo_limite=480, cantidad_mesas=10),
        EscenarioSimulacion("8 mesas", tiempo_limite=480, cantidad_mesas=8),
        EscenarioSimulacion("12 mesas", tiempo_limite=480, cantidad_mesas=12),
        EscenarioSimulacion("15 mesas", tiempo_limite=480, cantidad_mesas=15),
    ]
    
    comparar_escenarios(escenarios)


if __name__ == "__main__":
    main()