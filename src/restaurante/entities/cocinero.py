"""
Clase que representa el cocinero del restaurante.
"""

from ..core.estado import EstadoCocinero


class Cocinero:
    """Representa el cocinero del restaurante."""
    
    def __init__(self):
        """Inicializa el cocinero."""
        self.estado = EstadoCocinero.LIBRE
        self.timestamp_libre_en = 0.0  # Momento en que estará libre
    
    def ocupar_cocinando(self, duracion: float):
        """
        Ocupa al cocinero preparando comida.
        
        Args:
            duracion: Duración de la preparación (en minutos).
        """
        self.estado = EstadoCocinero.COCINANDO
        self.timestamp_libre_en += duracion
    
    def liberar(self):
        """Libera al cocinero."""
        self.estado = EstadoCocinero.LIBRE
    
    def está_libre(self):
        """Retorna True si el cocinero está disponible."""
        return self.estado == EstadoCocinero.LIBRE
    
    def __repr__(self):
        return f"Cocinero({self.estado.value})"