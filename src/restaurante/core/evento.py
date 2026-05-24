"""
Clase base para todos los eventos de la simulación.
"""

from abc import ABC, abstractmethod


class Evento(ABC):
    """
    Clase base para todos los eventos en la simulación.
    
    Cada evento tiene un timestamp y una lógica que se ejecuta
    cuando el reloj de simulación llega a ese momento.
    """
    
    def __init__(self, timestamp: float):
        """
        Inicializa un evento.
        
        Args:
            timestamp: Momento en el que este evento debe ejecutarse (en minutos).
        """
        self.timestamp = timestamp
    
    @abstractmethod
    def ejecutar(self, simulacion):
        """
        Ejecuta la lógica del evento y retorna lista de nuevos eventos generados.
        
        Args:
            simulacion: Instancia de Simulacion (para acceder al estado global).
        
        Returns:
            Lista de objetos Evento que este evento genera.
        """
        pass
    
    def __lt__(self, otro):
        """Para que funcione correctamente en la min-heap de eventos."""
        return self.timestamp < otro.timestamp
    
    def __repr__(self):
        return f"{self.__class__.__name__}(ts={self.timestamp})"