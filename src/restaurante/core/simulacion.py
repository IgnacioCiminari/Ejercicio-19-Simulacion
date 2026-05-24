"""
Clase Simulacion: orquestador central de la simulación.
"""

import heapq
import random

from .evento import Evento
from .estado import CANTIDAD_MESAS
from ..entities import Grupo, Mesa, Mozo, Cocinero
from ..events import LlegadaGrupo
from ..stats import Estadisticas


class Simulacion:
    """
    Orquestador central de la simulación en tiempo discreto.
    
    Mantiene:
    - Reloj de simulación (clock)
    - Cola de eventos ordenada por timestamp (event_queue)
    - Estado global (mesas, mozo, cocinero, colas, stats)
    """
    
    def __init__(self, tiempo_limite: float = 480, seed: int = 42):
        """
        Inicializa la simulación.
        
        Args:
            tiempo_limite: Cantidad de minutos a simular (default 480 = 8 horas).
            seed: Seed para reproducibilidad de números aleatorios.
        """
        random.seed(seed)
        
        self.clock = 0.0
        self.tiempo_limite = tiempo_limite
        self.event_queue = []  # Min-heap de eventos
        
        # Infraestructura
        self.mesas = [Mesa(i) for i in range(CANTIDAD_MESAS)]
        self.mozo = Mozo()
        self.cocinero = Cocinero()
        
        # Colas
        self.cola_espera_mesa = []  # Máx 1 grupo esperando mesa
        self.cola_grupos_por_atender = []  # Grupos sentados esperando ser atendidos
        self.cola_pedidos_por_preparar = []  # Pedidos esperando cocina
        self.cola_comidas_preparadas = []  # Pedidos listos, esperando mozo
        
        # Estadísticas
        self.stats = Estadisticas()
    
    def agregar_evento(self, evento: Evento):
        """
        Agrega un evento a la cola ordenada por timestamp.
        
        Args:
            evento: Instancia de Evento a agendar.
        """
        heapq.heappush(self.event_queue, evento)
    
    def extraer_evento(self) -> Evento:
        """
        Extrae el próximo evento (menor timestamp) de la cola.
        
        Returns:
            Evento con menor timestamp.
        """
        return heapq.heappop(self.event_queue)
    
    def simular(self):
        """
        Ejecuta el loop principal de la simulación.
        
        Procesa eventos en orden cronológico hasta que se terminen
        los eventos o se alcance el tiempo_limite.
        """
        # Agendar primer evento: llegada en t=0
        self.agregar_evento(LlegadaGrupo(0))
        
        while self.event_queue and self.clock <= self.tiempo_limite:
            # Extraer próximo evento
            evento = self.extraer_evento()
            
            # Avanzar reloj
            self.clock = evento.timestamp
            
            # Ejecutar evento y obtener nuevos eventos
            nuevos_eventos = evento.ejecutar(self)
            
            # Agendar nuevos eventos si están dentro del tiempo límite
            for nuevo_evento in nuevos_eventos:
                if nuevo_evento.timestamp <= self.tiempo_limite:
                    self.agregar_evento(nuevo_evento)
    
    def obtener_resumen(self):
        """Obtiene el resumen de estadísticas."""
        return self.stats.calcular_metricas(self.clock)
    
    def generar_reporte(self, archivo_csv='grupos.csv'):
        """
        Genera reporte CSV y resumen en pantalla.
        
        Args:
            archivo_csv: Ruta del archivo CSV a generar.
        """
        self.stats.generar_csv(archivo_csv)
        self.stats.tiempo_total_simulacion = self.clock
        self.stats.imprimir_resumen()