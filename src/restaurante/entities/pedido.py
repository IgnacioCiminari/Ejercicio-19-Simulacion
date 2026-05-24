"""
Clase que representa un pedido en la cocina.
"""


class Pedido:
    """Representa un pedido de comida."""
    
    _contador = 0
    
    def __init__(self, grupo, menú: int):
        """
        Inicializa un pedido.
        
        Args:
            grupo: Instancia de Grupo que hizo el pedido.
            menú: Menú elegido (1 o 2).
        """
        Pedido._contador += 1
        self.id = Pedido._contador
        self.grupo = grupo
        self.menú = menú
    
    def __repr__(self):
        return f"Pedido({self.id}, grupo={self.grupo.id}, menú={self.menú})"