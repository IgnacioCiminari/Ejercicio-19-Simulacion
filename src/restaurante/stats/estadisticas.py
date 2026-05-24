"""
Sistema de estadísticas y reporte para la simulación.
"""

import csv
from pathlib import Path


class Estadisticas:
    """Colecta y analiza estadísticas de la simulación."""
    
    def __init__(self):
        """Inicializa el colector de estadísticas."""
        self.grupos_atendidos = 0
        self.grupos_rechazados = 0
        self.grupos_data = []  # Lista de dicts con datos de cada grupo
        
        self.tiempo_ocupacion_mozo = 0.0
        self.tiempo_ocupacion_cocinero = 0.0
        self.tiempo_total_simulacion = 0.0
    
    def registrar_grupo_atendido(self, grupo):
        """Registra que un grupo fue atendido."""
        self.grupos_atendidos += 1
        self.grupos_data.append({
            'grupo_id': grupo.id,
            'tamaño': grupo.tamaño,
            'menú': grupo.menú,
            'timestamp_llegada': grupo.timestamp_llegada,
            'timestamp_sentado': grupo.timestamp_sentado,
            'timestamp_pedido_tomado': grupo.timestamp_pedido_tomado,
            'timestamp_comida_entregada': grupo.timestamp_comida_entregada,
            'timestamp_comida_consumida': grupo.timestamp_comida_consumida,
        })
    
    def registrar_grupo_rechazado(self):
        """Registra que un grupo fue rechazado."""
        self.grupos_rechazados += 1
    
    def registrar_grupo_completo(self, grupo):
        """Completa el registro de un grupo con sus timestamps finales."""
        # Buscar el grupo en la lista y actualizar si ya existe
        for data in self.grupos_data:
            if data['grupo_id'] == grupo.id:
                data['timestamp_sentado'] = grupo.timestamp_sentado
                data['timestamp_pedido_tomado'] = grupo.timestamp_pedido_tomado
                data['timestamp_comida_entregada'] = grupo.timestamp_comida_entregada
                data['timestamp_comida_consumida'] = grupo.timestamp_comida_consumida
                break
    
    def calcular_metricas(self, tiempo_total):
        """Calcula métricas a partir de los datos recolectados."""
        metricas = {}
        metricas['tiempo_total_simulacion'] = tiempo_total
        
        # Total de grupos
        metricas['total_grupos'] = self.grupos_atendidos + self.grupos_rechazados
        metricas['grupos_atendidos'] = self.grupos_atendidos
        metricas['grupos_rechazados'] = self.grupos_rechazados
        metricas['porcentaje_rechazo'] = (
            (self.grupos_rechazados / metricas['total_grupos'] * 100)
            if metricas['total_grupos'] > 0 else 0
        )
        
        # Tiempos de espera
        tiempos_espera_mesa = []
        tiempos_espera_comida = []
        tiempos_totales = []
        
        for data in self.grupos_data:
            # Espera mesa: desde llegada hasta sentado
            if data['timestamp_sentado'] is not None:
                espera_mesa = data['timestamp_sentado'] - data['timestamp_llegada']
                tiempos_espera_mesa.append(espera_mesa)
            
            # Espera comida: desde sentado hasta comida entregada
            if data['timestamp_sentado'] is not None and data['timestamp_comida_entregada'] is not None:
                espera_comida = data['timestamp_comida_entregada'] - data['timestamp_sentado']
                tiempos_espera_comida.append(espera_comida)
            
            # Tiempo total: llegada a consumo terminado
            if data['timestamp_comida_consumida'] is not None:
                tiempo_total = data['timestamp_comida_consumida'] - data['timestamp_llegada']
                tiempos_totales.append(tiempo_total)
        
        # Promedios y máximos
        metricas['tiempo_promedio_espera_mesa'] = (
            sum(tiempos_espera_mesa) / len(tiempos_espera_mesa)
            if tiempos_espera_mesa else 0
        )
        metricas['tiempo_maximo_espera_mesa'] = (
            max(tiempos_espera_mesa) if tiempos_espera_mesa else 0
        )
        
        metricas['tiempo_promedio_espera_comida'] = (
            sum(tiempos_espera_comida) / len(tiempos_espera_comida)
            if tiempos_espera_comida else 0
        )
        metricas['tiempo_maximo_espera_comida'] = (
            max(tiempos_espera_comida) if tiempos_espera_comida else 0
        )
        
        metricas['tiempo_promedio_total'] = (
            sum(tiempos_totales) / len(tiempos_totales)
            if tiempos_totales else 0
        )
        metricas['tiempo_maximo_total'] = (
            max(tiempos_totales) if tiempos_totales else 0
        )
        
        return metricas
    
    def generar_csv(self, ruta_salida='grupos.csv'):
        """Genera un CSV con los datos de cada grupo."""
        ruta = Path(ruta_salida)
        
        if not self.grupos_data:
            print(f"No hay datos para escribir en {ruta}")
            return
        
        # Agregar columnas calculadas
        datos_con_calculos = []
        for data in self.grupos_data:
            fila = data.copy()
            
            # Tiempos de espera y totales
            if fila['timestamp_sentado'] is not None:
                fila['espera_mesa'] = fila['timestamp_sentado'] - fila['timestamp_llegada']
            else:
                fila['espera_mesa'] = None
            
            if fila['timestamp_comida_entregada'] is not None and fila['timestamp_sentado'] is not None:
                fila['espera_comida'] = fila['timestamp_comida_entregada'] - fila['timestamp_sentado']
            else:
                fila['espera_comida'] = None
            
            if fila['timestamp_comida_consumida'] is not None:
                fila['tiempo_total'] = fila['timestamp_comida_consumida'] - fila['timestamp_llegada']
            else:
                fila['tiempo_total'] = None
            
            datos_con_calculos.append(fila)
        
        # Escribir CSV
        fieldnames = [
            'grupo_id', 'tamaño', 'menú',
            'timestamp_llegada', 'timestamp_sentado',
            'timestamp_pedido_tomado', 'timestamp_comida_entregada',
            'timestamp_comida_consumida',
            'espera_mesa', 'espera_comida', 'tiempo_total'
        ]
        
        with open(ruta, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for fila in datos_con_calculos:
                writer.writerow({campo: fila.get(campo) for campo in fieldnames})
        
        print(f"CSV generado: {ruta}")
    
    def imprimir_resumen(self):
        """Imprime un resumen de estadísticas en pantalla."""
        print("\n" + "=" * 70)
        print("RESUMEN DE SIMULACIÓN".center(70))
        print("=" * 70)
        
        metricas = self.calcular_metricas(self.tiempo_total_simulacion)
        
        print(f"\nTiempo total de simulación: {metricas['tiempo_total_simulacion']:.2f} minutos")
        print(f"\nGRUPOS:")
        print(f"  Total llegadas:           {metricas['total_grupos']}")
        print(f"  Atendidos:                {metricas['grupos_atendidos']}")
        print(f"  Rechazados:               {metricas['grupos_rechazados']}")
        print(f"  % Rechazo:                {metricas['porcentaje_rechazo']:.2f}%")
        
        print(f"\nTIEMPOS DE ESPERA (minutos):")
        print(f"  Mesa - Promedio:          {metricas['tiempo_promedio_espera_mesa']:.2f}")
        print(f"  Mesa - Máximo:            {metricas['tiempo_maximo_espera_mesa']:.2f}")
        print(f"  Comida - Promedio:        {metricas['tiempo_promedio_espera_comida']:.2f}")
        print(f"  Comida - Máximo:          {metricas['tiempo_maximo_espera_comida']:.2f}")
        
        print(f"\nTIEMPO TOTAL EN SISTEMA (minutos):")
        print(f"  Promedio:                 {metricas['tiempo_promedio_total']:.2f}")
        print(f"  Máximo:                   {metricas['tiempo_maximo_total']:.2f}")
        
        print("\n" + "=" * 70 + "\n")