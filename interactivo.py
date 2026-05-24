"""
Interfaz interactiva para ejecutar simulación con parámetros custom.
Permite ajustar valores sin editar archivos.
"""

from src.restaurante.core import Simulacion
from src.restaurante.entities import Mesa


def get_int(prompt, default, min_val=1, max_val=None):
    """Obtiene un int del usuario con validación."""
    while True:
        try:
            val = input(f"{prompt} [{default}]: ").strip()
            if not val:
                return default
            val = int(val)
            if val < min_val:
                print(f"Error: debe ser >= {min_val}")
                continue
            if max_val and val > max_val:
                print(f"Error: debe ser <= {max_val}")
                continue
            return val
        except ValueError:
            print("Error: ingrese un número entero")


def get_float(prompt, default, min_val=0):
    """Obtiene un float del usuario con validación."""
    while True:
        try:
            val = input(f"{prompt} [{default}]: ").strip()
            if not val:
                return default
            val = float(val)
            if val < min_val:
                print(f"Error: debe ser >= {min_val}")
                continue
            return val
        except ValueError:
            print("Error: ingrese un número decimal")


def menu_principal():
    """Menú principal interactivo."""
    print("\n" + "=" * 70)
    print("SIMULADOR DE RESTAURANTE - CONFIGURACIÓN INTERACTIVA".center(70))
    print("=" * 70)
    
    # Recolectar parámetros
    print("\n📋 PARÁMETROS DE SIMULACIÓN:\n")
    
    tiempo_limite = get_int(
        "Tiempo de simulación (minutos)",
        default=480,
        max_val=10000
    )
    
    cantidad_mesas = get_int(
        "Cantidad de mesas",
        default=10,
        max_val=50
    )
    
    intervalo_llegadas = get_int(
        "Intervalo entre llegadas (minutos)",
        default=10,
        max_val=60
    )
    
    print("\n⏱️  TIEMPOS DE PREPARACIÓN:\n")
    
    tiempo_menu_1 = get_int(
        "Tiempo preparación menú 1 (minutos)",
        default=10,
        max_val=120
    )
    
    tiempo_menu_2 = get_int(
        "Tiempo preparación menú 2 (minutos)",
        default=15,
        max_val=120
    )
    
    print("\n⏳ TIEMPO DE CONSUMO:\n")
    
    tiempo_consumo_media = get_float(
        "Tiempo promedio de consumo (minutos)",
        default=60.0
    )
    
    tiempo_consumo_desvio = get_float(
        "Desviación estándar de consumo (minutos)",
        default=20.0
    )
    
    seed = get_int(
        "Seed para RNG (para reproducibilidad)",
        default=42
    )
    
    # Mostrar resumen
    print("\n" + "=" * 70)
    print("RESUMEN DE CONFIGURACIÓN".center(70))
    print("=" * 70)
    print(f"\nTiempo total: {tiempo_limite} minutos ({tiempo_limite/60:.1f} horas)")
    print(f"Mesas: {cantidad_mesas}")
    print(f"Intervalo llegadas: {intervalo_llegadas} minutos")
    print(f"Menú 1 preparación: {tiempo_menu_1} minutos")
    print(f"Menú 2 preparación: {tiempo_menu_2} minutos")
    print(f"Consumo: Normal({tiempo_consumo_media}, {tiempo_consumo_desvio})")
    print(f"Seed: {seed}")
    print("=" * 70)
    
    # Confirmar
    confirm = input("\n¿Ejecutar simulación con estos parámetros? (s/n): ").lower()
    if confirm != 's':
        print("Cancelado.")
        return
    
    # Ejecutar simulación
    print("\n🚀 Ejecutando simulación...\n")
    
    sim = Simulacion(tiempo_limite=tiempo_limite, seed=seed)
    
    # Sobrescribir parámetros
    if cantidad_mesas != 10:
        sim.mesas = [Mesa(i) for i in range(cantidad_mesas)]
    
    # Sobrescribir tiempos en el cocinero/estado
    from src.restaurante.core import estado
    estado.TIEMPOS_PREPARACION[1] = tiempo_menu_1
    estado.TIEMPOS_PREPARACION[2] = tiempo_menu_2
    estado.INTERVALO_LLEGADAS = intervalo_llegadas
    estado.TIEMPO_CONSUMO_MEDIA = tiempo_consumo_media
    estado.TIEMPO_CONSUMO_DESVIO = tiempo_consumo_desvio
    
    # Simular
    sim.simular()
    sim.stats.tiempo_total_simulacion = sim.clock
    
    # Generar reportes
    archivo_csv = f"grupos_config_{seed}.csv"
    sim.stats.generar_csv(archivo_csv)
    sim.stats.imprimir_resumen()
    
    print(f"\n✅ Simulación completada.")
    print(f"   CSV guardado: {archivo_csv}")


def main():
    """Punto de entrada."""
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nCancelado por usuario.")


if __name__ == "__main__":
    main()