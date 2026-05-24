# Simulación de Restaurante - Event-Driven Architecture

Una **simulación discreta en tiempo real** de un restaurante con arquitectura **event-driven**. Modela la dinámica completa de un local con mesas, mozo, cocinero y colas.

---

## 📋 Características

✅ **Event-Driven Architecture**
- Cola de prioridad ordenada por timestamp
- 5 eventos principales: LlegadaGrupo, PedidoTomado, ComidaPreparada, PedidoEntregado, ComidaConsumida
- Máquinas de estado para Mozo, Cocinero, Grupo, Mesa

✅ **Modelado Realista**
- Grupos de 2 o 4 personas
- 2 menús con tiempos de preparación diferentes
- Tiempos de consumo con distribución normal
- Colas con límites (máx 1 grupo esperando mesa)

✅ **Análisis Completo**
- CSV detallado con timeline de cada grupo
- Estadísticas agregadas (promedios, máximos)
- Análisis por tamaño, menú, franja horaria
- Comparación de escenarios (8 vs 10 vs 12 vs 15 mesas)
- Múltiples corridas con análisis estadístico

---

## 🚀 Quick Start

### Setup

```bash
# Clonar/descargar el proyecto
cd restaurante_sim

# Sincronizar con uv
uv sync

# Ejecutar simulación simple
uv run python main.py

# Ejecutar análisis adicional del CSV
uv run python analizar.py

# Ejecutar múltiples corridas
uv run python multiple_corridas.py

# Comparar escenarios diferentes
uv run python escenarios.py
```

### Output

- **`grupos.csv`**: Tabla con timeline de cada grupo (40+ filas, 11 columnas)
- **Consola**: Resumen de estadísticas y análisis

---

## 📁 Estructura de Carpetas

```
restaurante_sim/
├── pyproject.toml              # Config de uv
├── config.py                   # Parámetros de simulación (tiempo, mesas, tiempos, etc)
├── main.py                     # Simulación única + CSV
├── analizar.py                 # Análisis detallado del CSV
├── multiple_corridas.py        # N corridas con estadística
├── escenarios.py               # Comparar escenarios (8/10/12/15 mesas)
└── src/restaurante/
    ├── core/
    │   ├── evento.py           # Clase base Evento
    │   ├── estado.py           # Enums (EstadoMozo, EstadoCocinero, etc)
    │   └── simulacion.py       # Clase Simulacion (orquestrador)
    ├── entities/
    │   ├── grupo.py            # Entidad Grupo
    │   ├── mesa.py             # Entidad Mesa
    │   ├── mozo.py             # Entidad Mozo (máquina de estados)
    │   ├── cocinero.py         # Entidad Cocinero (máquina de estados)
    │   └── pedido.py           # Entidad Pedido
    ├── events/
    │   ├── llegada_grupo.py    # Evento: LlegadaGrupo
    │   ├── pedido_tomado.py    # Evento: PedidoTomado
    │   ├── comida_preparada.py # Evento: ComidaPreparada
    │   ├── pedido_entregado.py # Evento: PedidoEntregado
    │   └── comida_consumida.py # Evento: ComidaConsumida
    └── stats/
        └── estadisticas.py     # Colector de stats + CSV
```

---

## 🔧 Parámetros Configurables

En `config.py` o `core/estado.py`:

```python
TIEMPO_LIMITE_MINUTOS = 480        # 8 horas
CANTIDAD_MESAS = 10

INTERVALO_LLEGADAS = 10            # minutos
TIEMPOS_PREPARACION = {1: 10, 2: 15}  # minutos
TIEMPO_CONSUMO_MEDIA = 60          # minutos
TIEMPO_CONSUMO_DESVIO = 20         # minutos
```

Cambiar estos valores y ejecutar de nuevo simula **escenarios alternativos**.

---

## 📊 Ejemplo de Salida

### Resumen de Simulación

```
======================================================================
                        RESUMEN DE SIMULACIÓN
======================================================================

Tiempo total de simulación: 480.00 minutos

GRUPOS:
  Total llegadas:           40
  Atendidos:                35
  Rechazados:               5
  % Rechazo:                12.50%

TIEMPOS DE ESPERA (minutos):
  Mesa - Promedio:          0.00
  Mesa - Máximo:            0.00
  Comida - Promedio:        38.29
  Comida - Máximo:          59.28

TIEMPO TOTAL EN SISTEMA (minutos):
  Promedio:                 103.54
  Máximo:                   174.04
```

### Análisis Detallado

```
ANÁLISIS POR TAMAÑO DE GRUPO
Grupos de 2 personas:
  Cantidad: 17
  Tiempo promedio en sistema: 95.43 min
  Espera de comida promedio: 33.81 min

Grupos de 4 personas:
  Cantidad: 18
  Tiempo promedio en sistema: 111.65 min
  Espera de comida promedio: 42.77 min
```

### CSV (grupos.csv)

```
grupo_id,tamaño,menú,timestamp_llegada,timestamp_sentado,...,espera_mesa,espera_comida,tiempo_total
1,2,1,0,0,...,0,16,81.47
2,4,1,10,10,...,0,16,108.20
3,2,2,20,20,...,0,21,83.95
...
```

---

## 🎯 Casos de Uso

1. **Optimización de infraestructura**: ¿Cuántas mesas necesito para limitar rechazo a <5%?
   ```python
   escenarios = [
       EscenarioSimulacion("8 mesas", cantidad_mesas=8),
       EscenarioSimulacion("10 mesas", cantidad_mesas=10),
       EscenarioSimulacion("12 mesas", cantidad_mesas=12),
   ]
   comparar_escenarios(escenarios)
   ```

2. **Análisis de picos**: ¿En qué franja horaria hay mayor espera?
   ```bash
   uv run python analizar.py  # Ver sección "ANÁLISIS TEMPORAL"
   ```

3. **Estadística robusta**: Hacer 10 corridas con seeds diferentes y comparar varianza
   ```bash
   uv run python multiple_corridas.py  # Cambia cantidad_corridas=10
   ```

---

## 🏗️ Arquitectura

### Event-Driven Loop

```
1. Inicializar: crear mesas, mozo, cocinero, agendar LlegadaGrupo(t=0)
2. LOOP PRINCIPAL:
   a. Extraer evento con menor timestamp
   b. Avanzar reloj a ese timestamp
   c. Ejecutar evento → obtener nuevos eventos
   d. Insertar nuevos eventos en event_queue
   e. Repetir hasta event_queue vacía o clock > tiempo_limite
3. Generar estadísticas y CSV
```

### Máquinas de Estado

**Mozo**:
- `LIBRE` → `TOMANDO_PEDIDO` → evento `PedidoTomado`
- `LIBRE` → `ENTREGANDO_COMIDA` → evento `PedidoEntregado`

**Cocinero**:
- `LIBRE` → `COCINANDO` → evento `ComidaPreparada`

**Grupo**:
- `ESPERANDO_MESA` → `SIENDO_ATENDIDO` → `ESPERANDO_COMIDA` → `COMIENDO` → `IDO`

---

## 🔍 Validaciones Internas

✓ Colas correctas (grupos vs pedidos vs comidas preparadas)  
✓ Prioridad del mozo (pedidos > comidas)  
✓ Límite de cola espera mesa (máx 1)  
✓ Máximas 10 mesas disponibles  
✓ Timestamps en orden (heapq garantiza)  

---

## 📈 Posibles Mejoras Futuras

- [ ] Gráficos (matplotlib): utilización vs tiempo, distribuciones
- [ ] Simulación de "horas pico" (intervalos variables)
- [ ] Múltiples mozos o cocineros
- [ ] Optimización de layout de mesas
- [ ] Integración con base de datos para históricos

---

## 📝 Notas de Implementación

- **Seed**: Fijo (42) por defecto para reproducibilidad. Cambiar para variabilidad.
- **CSV**: Los tiempos son en minutos (float). Cambiar a formato HH:MM:SS en analizar.py si necesario.
- **Cola espera**: En el análisis original, máx 1 grupo. Implementado así.
- **Mozo**: Prioridad es tomar pedidos (de grupos sentados) antes que entregar comidas.

---

## 👤 Autor

Simulación desarrollada con arquitectura event-driven modular y escalable.

---

## 📄 Licencia

MIT (libre para usar y modificar)