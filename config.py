"""
Configuración de parámetros de la simulación.
Fácil de ajustar para experimentar con diferentes escenarios.
"""

# Tiempo de simulación
TIEMPO_LIMITE_MINUTOS = 480  # 8 horas

# Infraestructura
CANTIDAD_MESAS = 10
INTERVALO_LLEGADAS = 10  # minutos entre llegadas

# Tiempos de atención
DURACION_ENTREGA = 2  # minutos
TIEMPO_POR_PERSONA_PEDIDO = 1  # minuto por persona

# Preparación de comida
TIEMPOS_PREPARACION = {
    1: 10,  # Menú 1: 10 minutos
    2: 15,  # Menú 2: 15 minutos
}

# Tiempo de consumo (distribución normal)
TIEMPO_CONSUMO_MEDIA = 60  # minutos
TIEMPO_CONSUMO_DESVIO = 20  # minutos

# Grupos
TAMAÑOS_GRUPO = [2, 4]

# Seed para reproducibilidad
SEED = 42


def describe_config():
    """Imprime la configuración actual."""
    print("=" * 70)
    print("CONFIGURACIÓN DE LA SIMULACIÓN".center(70))
    print("=" * 70)
    print(f"\nTiempo de simulación: {TIEMPO_LIMITE_MINUTOS} minutos ({TIEMPO_LIMITE_MINUTOS / 60:.1f} horas)")
    print(f"Cantidad de mesas: {CANTIDAD_MESAS}")
    print(f"Intervalo entre llegadas: {INTERVALO_LLEGADAS} minutos")
    print(f"\nTiempos:")
    print(f"  Toma de pedido: {TIEMPO_POR_PERSONA_PEDIDO} min/persona")
    print(f"  Entrega de comida: {DURACION_ENTREGA} minutos")
    print(f"  Preparación menú 1: {TIEMPOS_PREPARACION[1]} minutos")
    print(f"  Preparación menú 2: {TIEMPOS_PREPARACION[2]} minutos")
    print(f"  Consumo: Normal(media={TIEMPO_CONSUMO_MEDIA}, desvío={TIEMPO_CONSUMO_DESVIO})")
    print(f"\nTamaños de grupo: {TAMAÑOS_GRUPO}")
    print(f"Seed: {SEED}")
    print("=" * 70 + "\n")