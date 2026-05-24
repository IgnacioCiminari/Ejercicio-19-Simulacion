"""
Clase que representa un grupo de clientes.
"""

from ..core.estado import EstadoGrupo


class Grupo:
    """Representa un grupo de clientes."""
    
    _contador = 0
    
    def __init__(self, tamaño: int, menú: int, timestamp_llegada: float):
        """
        Inicializa un grupo de clientes.
        
        Args:
            tamaño: Cantidad de personas (2 o 4).
            menú: Menú elegido (1 o 2).
            timestamp_llegada: Momento en que llega el grupo.
        """
        Grupo._contador += 1
        self.id = Grupo._contador
        self.tamaño = tamaño
        self.menú = menú
        self.estado = EstadoGrupo.ESPERANDO_MESA
        
        # Timeline de eventos
        self.timestamp_llegada = timestamp_llegada
        self.timestamp_sentado = None
        self.timestamp_pedido_tomado = None
        self.timestamp_comida_entregada = None
        self.timestamp_comida_consumida = None
        
        # Referencia a la mesa (si la ocupa)
        self.mesa = None
    
    def __repr__(self):
        return f"Grupo({self.id}, tamaño={self.tamaño}, menú={self.menú}, estado={self.estado.value})"