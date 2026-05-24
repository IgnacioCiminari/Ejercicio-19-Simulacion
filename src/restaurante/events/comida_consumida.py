"""
Evento: El grupo termina de comer y se retira.
"""

from ..core.evento import Evento
from ..core.estado import EstadoGrupo, TIEMPO_POR_PERSONA_PEDIDO


class ComidaConsumida(Evento):
    """
    Se dispara cuando un grupo termina de comer y se retira del restaurante.
    
    Lógica:
    1. Mesa se libera.
    2. Grupo se va (estado = IDO, registrar estadísticas).
    3. Revisa cola_espera_mesa:
       - Si hay grupo esperando: sentarlo en la mesa.
         ¿Mozo libre? SÍ: genera PedidoTomado. NO: grupo espera.
    """
    
    def __init__(self, timestamp: float, grupo):
        super().__init__(timestamp)
        self.grupo = grupo
    
    def ejecutar(self, simulacion):
        """Ejecuta el evento de comida consumida."""
        nuevos_eventos = []
        
        # Liberar mesa
        mesa = self.grupo.mesa
        mesa.liberar()
        self.grupo.estado = EstadoGrupo.IDO
        self.grupo.timestamp_comida_consumida = self.timestamp
        
        # Registrar estadísticas
        simulacion.stats.registrar_grupo_completo(self.grupo)
        
        # Revisar cola de espera
        if simulacion.cola_espera_mesa:
            # Hay grupo esperando: sentarlo
            grupo_esperando = simulacion.cola_espera_mesa.pop(0)
            mesa.ocupar(grupo_esperando)
            grupo_esperando.estado = EstadoGrupo.SIENDO_ATENDIDO
            grupo_esperando.timestamp_sentado = self.timestamp
            
            # ¿Mozo libre?
            if simulacion.mozo.está_libre():
                # Tomar pedido inmediatamente
                from .pedido_tomado import PedidoTomado
                duracion_toma = grupo_esperando.tamaño * TIEMPO_POR_PERSONA_PEDIDO
                timestamp_pedido = self.timestamp + duracion_toma
                nuevos_eventos.append(PedidoTomado(timestamp_pedido, grupo_esperando))
                simulacion.mozo.ocupar_tomando_pedido(duracion_toma)
            else:
                # Mozo ocupado: grupo espera en cola_grupos_por_atender
                simulacion.cola_grupos_por_atender.append(grupo_esperando)
        
        return nuevos_eventos