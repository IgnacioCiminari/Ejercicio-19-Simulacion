"""
Clase que representa una mesa del restaurante.
"""

from ..core.estado import EstadoMesa


class Mesa:
    """Representa una mesa física en el restaurante."""
    
    def __init__(self, id: int):
        """
        Inicializa una mesa.
        
        Args:
            id: Identificador único de la mesa.
        """
        self.id = id
        self.estado = EstadoMesa.LIBRE
        self.grupo_actual = None
    
    def ocupar(self, grupo):
        """Ocupa la mesa con un grupo."""
        self.estado = EstadoMesa.OCUPADA
        self.grupo_actual = grupo
        grupo.mesa = self
    
    def liberar(self):
        """Libera la mesa."""
        self.estado = EstadoMesa.LIBRE
        self.grupo_actual = None
    
    def está_libre(self):
        """Retorna True si la mesa está disponible."""
        return self.estado == EstadoMesa.LIBRE
    
    def __repr__(self):
        return f"Mesa({self.id}, {self.estado.value})"