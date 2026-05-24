"""
Estados y constantes de la simulación.
"""

from enum import Enum


class EstadoMozo(Enum):
    """Estados del mozo."""
    LIBRE = "libre"
    TOMANDO_PEDIDO = "tomando_pedido"
    ENTREGANDO_COMIDA = "entregando_comida"


class EstadoCocinero(Enum):
    """Estados del cocinero."""
    LIBRE = "libre"
    COCINANDO = "cocinando"


class EstadoGrupo(Enum):
    """Estados del grupo de clientes."""
    ESPERANDO_MESA = "esperando_mesa"
    SIENDO_ATENDIDO = "siendo_atendido"
    ESPERANDO_COMIDA = "esperando_comida"
    COMIENDO = "comiendo"
    IDO = "ido"


class EstadoMesa(Enum):
    """Estados de una mesa."""
    LIBRE = "libre"
    OCUPADA = "ocupada"


# Constantes
CANTIDAD_MESAS = 10
INTERVALO_LLEGADAS = 10  # minutos
DURACION_ENTREGA = 2  # minutos
TIEMPO_POR_PERSONA_PEDIDO = 1  # minuto

# Tiempos de preparación por menú (minutos)
TIEMPOS_PREPARACION = {
    1: 10,
    2: 15,
}

# Parámetros de tiempo de consumo (normal: media, desv estándar)
TIEMPO_CONSUMO_MEDIA = 60  # minutos
TIEMPO_CONSUMO_DESVIO = 20  # minutos

# Tamaños de grupo posibles
TAMAÑOS_GRUPO = [2, 4]