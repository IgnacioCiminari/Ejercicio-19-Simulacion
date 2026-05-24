"""
Evento: El mozo entrega el pedido a la mesa.
"""

import random
from ..core.evento import Evento
from ..core.estado import EstadoGrupo, TIEMPO_CONSUMO_MEDIA, TIEMPO_CONSUMO_DESVIO, TIEMPO_POR_PERSONA_PEDIDO


class PedidoEntregado(Evento):
    """
    Se dispara cuando el mozo entrega un pedido a una mesa.
    
    Lógica:
    1. Grupo pasa a "comiendo".
    2. Genera ComidaConsumida (timestamp = ahora + N(60, 20)).
    3. Mozo revisa colas (PRIORIDAD: pedidos > comidas):
       - Si cola_pedidos_pendientes no vacía: tomar siguiente, genera PedidoTomado.
       - Else si cola_comidas_preparadas no vacía: entregar siguiente, genera PedidoEntregado.
       - Else: mozo se libera.
    """
    
    def __init__(self, timestamp: float, pedido):
        super().__init__(timestamp)
        self.pedido = pedido
    
    def ejecutar(self, simulacion):
        """Ejecuta el evento de pedido entregado."""
        nuevos_eventos = []
        grupo = self.pedido.grupo
        
        # Grupo pasa a "comiendo"
        grupo.estado = EstadoGrupo.COMIENDO
        grupo.timestamp_comida_entregada = self.timestamp
        
        # Generar ComidaConsumida (tiempo normal)
        tiempo_consumo = random.gauss(TIEMPO_CONSUMO_MEDIA, TIEMPO_CONSUMO_DESVIO)
        tiempo_consumo = max(1, tiempo_consumo)  # Asegurar que sea positivo
        timestamp_consumo_terminado = self.timestamp + tiempo_consumo
        
        from .comida_consumida import ComidaConsumida
        nuevos_eventos.append(ComidaConsumida(timestamp_consumo_terminado, grupo))
        
        # Mozo revisa colas (PRIORIDAD: grupos por atender > comidas preparadas)
        if simulacion.cola_grupos_por_atender:
            # Hay pedidos pendientes: tomar siguiente
            siguiente_grupo = simulacion.cola_grupos_por_atender.pop(0)
            duracion_toma = siguiente_grupo.tamaño * TIEMPO_POR_PERSONA_PEDIDO
            timestamp_siguiente = self.timestamp + duracion_toma
            from .pedido_tomado import PedidoTomado
            nuevos_eventos.append(PedidoTomado(timestamp_siguiente, siguiente_grupo))
            simulacion.mozo.ocupar_tomando_pedido(duracion_toma)
        elif simulacion.cola_comidas_preparadas:
            # Hay comidas preparadas: entregar siguiente
            siguiente_comida = simulacion.cola_comidas_preparadas.pop(0)
            timestamp_siguiente = self.timestamp + 2
            nuevos_eventos.append(PedidoEntregado(timestamp_siguiente, siguiente_comida))
            simulacion.mozo.ocupar_entregando_comida(2)
        else:
            # Ambas colas vacías: mozo se libera
            simulacion.mozo.liberar()
        
        return nuevos_eventos