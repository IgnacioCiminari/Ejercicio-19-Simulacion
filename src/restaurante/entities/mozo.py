"""
Clase que representa al mozo del restaurante.
"""

from ..core.estado import EstadoMozo


class Mozo:
    """Representa el mozo del restaurante."""
    
    def __init__(self):
        """Inicializa el mozo."""
        self.estado = EstadoMozo.LIBRE
        self.timestamp_libre_en = 0.0  # Momento en que estará libre
    
    def ocupar_tomando_pedido(self, duracion: float):
        """
        Ocupa al mozo tomando un pedido.
        
        Args:
            duracion: Duración de la toma del pedido (en minutos).
        """
        self.estado = EstadoMozo.TOMANDO_PEDIDO
        self.timestamp_libre_en += duracion
    
    def ocupar_entregando_comida(self, duracion: float = 2):
        """
        Ocupa al mozo entregando comida.
        
        Args:
            duracion: Duración de la entrega (en minutos), default 2.
        """
        self.estado = EstadoMozo.ENTREGANDO_COMIDA
        self.timestamp_libre_en += duracion
    
    def liberar(self):
        """Libera al mozo."""
        self.estado = EstadoMozo.LIBRE
    
    def está_libre(self):
        """Retorna True si el mozo está disponible."""
        return self.estado == EstadoMozo.LIBRE
    
    def __repr__(self):
        return f"Mozo({self.estado.value})"