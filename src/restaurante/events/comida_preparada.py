"""
Evento: La comida está lista en la cocina.
"""

from ..core.evento import Evento
from ..core.estado import TIEMPOS_PREPARACION


class ComidaPreparada(Evento):
    """
    Se dispara cuando el cocinero termina de preparar una comida.
    
    Lógica:
    1. ¿Mozo libre? 
       SÍ: genera PedidoEntregado inmediatamente.
       NO: encola en cola_comidas_preparadas.
    2. Cocinero revisa cola_pedidos_pendientes.
       Si hay: toma siguiente, genera ComidaPreparada.
       Si no: se libera.
    """
    
    def __init__(self, timestamp: float, pedido):
        super().__init__(timestamp)
        self.pedido = pedido
    
    def ejecutar(self, simulacion):
        """Ejecuta el evento de comida preparada."""
        nuevos_eventos = []
        
        # ¿Mozo libre?
        if simulacion.mozo.está_libre():
            # Entregar inmediatamente
            from .pedido_entregado import PedidoEntregado
            timestamp_entrega = self.timestamp + 2  # 2 minutos
            nuevos_eventos.append(PedidoEntregado(timestamp_entrega, self.pedido))
            simulacion.mozo.ocupar_entregando_comida(2)
        else:
            # Encolar comida preparada
            simulacion.cola_comidas_preparadas.append(self.pedido)
        
        # Cocinero revisa cola_pedidos_por_preparar
        if simulacion.cola_pedidos_por_preparar:
            # Hay pedidos en espera: tomar siguiente
            siguiente_pedido = simulacion.cola_pedidos_por_preparar.pop(0)
            tiempo_preparacion = TIEMPOS_PREPARACION[siguiente_pedido.menú]
            simulacion.cocinero.ocupar_cocinando(tiempo_preparacion)
            timestamp_siguiente = self.timestamp + tiempo_preparacion
            nuevos_eventos.append(ComidaPreparada(timestamp_siguiente, siguiente_pedido))
        else:
            # Cola vacía: cocinero se libera
            simulacion.cocinero.liberar()
        
        return nuevos_eventos