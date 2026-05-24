"""
Evento: Llegada de un grupo de clientes.
"""

import random
from ..core.evento import Evento
from ..core.estado import EstadoGrupo, INTERVALO_LLEGADAS, TAMAÑOS_GRUPO
from ..entities.grupo import Grupo


class LlegadaGrupo(Evento):
    """
    Se dispara cuando llega un nuevo grupo de clientes.
    
    Lógica:
    1. Verifica si hay mesa disponible.
    2. Si hay mesa: asigna grupo, genera PedidoTomado si mozo libre.
    3. Si no hay mesa: encola en cola_espera_mesa si está vacía, sino rechaza.
    4. Genera próxima LlegadaGrupo (timestamp = ahora + 10 min).
    """
    
    def ejecutar(self, simulacion):
        """Ejecuta el evento de llegada de un grupo."""
        nuevos_eventos = []
        
        # Crear nuevo grupo
        tamaño = random.choice(TAMAÑOS_GRUPO)
        menú = random.choice([1, 2])
        grupo = Grupo(tamaño, menú, self.timestamp)
        
        # Buscar mesa disponible
        mesa_libre = None
        for mesa in simulacion.mesas:
            if mesa.está_libre():
                mesa_libre = mesa
                break
        
        if mesa_libre:
            # Hay mesa disponible: sentar grupo
            mesa_libre.ocupar(grupo)
            grupo.estado = EstadoGrupo.SIENDO_ATENDIDO
            grupo.timestamp_sentado = self.timestamp
            simulacion.stats.registrar_grupo_atendido(grupo)
            
            # ¿Mozo libre?
            if simulacion.mozo.está_libre():
                # Tomar pedido inmediatamente
                from .pedido_tomado import PedidoTomado
                duracion_toma = grupo.tamaño * 1  # 1 minuto por persona
                timestamp_pedido_tomado = self.timestamp + duracion_toma
                nuevos_eventos.append(PedidoTomado(timestamp_pedido_tomado, grupo))
                simulacion.mozo.ocupar_tomando_pedido(duracion_toma)
            else:
                # Mozo ocupado: grupo espera
                simulacion.cola_grupos_por_atender.append(grupo)
        else:
            # No hay mesa
            if simulacion.cola_espera_mesa:
                # Ya hay alguien esperando: rechazar
                simulacion.stats.registrar_grupo_rechazado()
            else:
                # Cola vacía: encolar
                simulacion.cola_espera_mesa.append(grupo)
                grupo.estado = EstadoGrupo.ESPERANDO_MESA
        
        # Generar próxima llegada
        nuevos_eventos.append(LlegadaGrupo(self.timestamp + INTERVALO_LLEGADAS))
        
        return nuevos_eventos