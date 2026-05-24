"""
Punto de entrada: ejecuta la simulación del restaurante.
"""

from src.restaurante.core import Simulacion


def main():
    """Ejecuta la simulación."""
    print("Iniciando simulación del restaurante...")
    print("Tiempo de simulación: 480 minutos (8 horas)\n")
    
    # Crear y ejecutar simulación
    sim = Simulacion(tiempo_limite=480, seed=42)
    sim.simular()
    
    # Generar reportes
    sim.generar_reporte(archivo_csv='grupos.csv')


if __name__ == "__main__":
    main()