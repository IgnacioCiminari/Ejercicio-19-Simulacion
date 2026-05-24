"""
Evento: El mozo termina de tomar un pedido.
"""

from ..core.evento import Evento
from ..core.estado import EstadoGrupo, TIEMPOS_PREPARACION, TIEMPO_POR_PERSONA_PEDIDO
from ..entities.pedido import Pedido


class PedidoTomado(Evento):
    """
    Se dispara cuando el mozo termina de tomar un pedido.
    
    Lógica:
    1. Crea pedido y lo envía a cocina.
    2. Grupo pasa a "esperando_comida".
    3. Si cocinero libre: genera ComidaPreparada inmediatamente.
    4. Si cocinero ocupado: encola en cola_pedidos_por_preparar.
    5. Revisa colas (prioridad: grupos por atender > comidas preparadas).
    6. Si ambas colas vacías: mozo se libera.
    """
    
    def __init__(self, timestamp: float, grupo):
        super().__init__(timestamp)
        self.grupo = grupo
    
    def ejecutar(self, simulacion):
        """Ejecuta el evento de pedido tomado."""
        nuevos_eventos = []
        
        # Grupo pasa a "esperando comida"
        self.grupo.estado = EstadoGrupo.ESPERANDO_COMIDA
        self.grupo.timestamp_pedido_tomado = self.timestamp
        
        # Crear pedido y enviar a cocina
        pedido = Pedido(self.grupo, self.grupo.menú)
        tiempo_preparacion = TIEMPOS_PREPARACION[self.grupo.menú]
        
        # ¿Cocinero libre?
        if simulacion.cocinero.está_libre():
            # Ocupar cocinero
            simulacion.cocinero.ocupar_cocinando(tiempo_preparacion)
            from .comida_preparada import ComidaPreparada
            timestamp_comida_lista = self.timestamp + tiempo_preparacion
            nuevos_eventos.append(ComidaPreparada(timestamp_comida_lista, pedido))
        else:
            # Encolar pedido para cocina
            simulacion.cola_pedidos_por_preparar.append(pedido)
        
        # Mozo revisa colas (PRIORIDAD: grupos por atender > comidas preparadas)
        if simulacion.cola_grupos_por_atender:
            # Hay grupos esperando ser atendidos: tomar siguiente pedido
            siguiente_grupo = simulacion.cola_grupos_por_atender.pop(0)
            duracion_toma = siguiente_grupo.tamaño * TIEMPO_POR_PERSONA_PEDIDO
            timestamp_siguiente_pedido = self.timestamp + duracion_toma
            nuevos_eventos.append(PedidoTomado(timestamp_siguiente_pedido, siguiente_grupo))
            simulacion.mozo.ocupar_tomando_pedido(duracion_toma)
        elif simulacion.cola_comidas_preparadas:
            # Hay comidas preparadas: entregar
            siguiente_comida = simulacion.cola_comidas_preparadas.pop(0)
            from .pedido_entregado import PedidoEntregado
            timestamp_entrega = self.timestamp + 2  # 2 minutos
            nuevos_eventos.append(PedidoEntregado(timestamp_entrega, siguiente_comida))
            simulacion.mozo.ocupar_entregando_comida(2)
        else:
            # Ambas colas vacías: mozo se libera
            simulacion.mozo.liberar()
        
        return nuevos_eventos