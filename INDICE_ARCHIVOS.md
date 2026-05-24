# 📑 Índice de Archivos - Simulación de Restaurante

## 📚 Documentación (LEÉME PRIMERO)

### 1. **INSTRUCCIONES_SETUP.txt**
- Guía paso a paso para instalar y ejecutar por primera vez
- Soluciona problemas comunes
- **Comienza aquí si es tu primer uso**

### 2. **README.md**
- Documentación técnica completa
- Descripción de características
- Explicación de parámetros configurables
- Casos de uso reales
- Leer después de setup inicial

### 3. **QUICK_COMMANDS.md**
- Guía rápida de comandos
- Qué comando ejecutar para cada tarea
- Tips y trucos
- Preguntas frecuentes

### 4. **SUMARIO_PROYECTO.md** (en /outputs/)
- Resumen ejecutivo del proyecto
- Resultados y benchmarks
- Checklist de funcionalidades
- Posibles extensiones

---

## 🚀 Scripts Ejecutables (Raíz del Proyecto)

### **main.py**
```bash
uv run python main.py
```
- Ejecuta una simulación simple (8 horas, 10 mesas)
- Genera: `grupos.csv`
- Output: Resumen de estadísticas en pantalla
- **Tiempo**: ~500ms
- **Mejor para**: Primer uso, verificación rápida

### **analizar.py**
```bash
uv run python analizar.py
```
- Analiza el CSV generado por `main.py`
- Desglose por:
  - Tamaño de grupo (2 vs 4 personas)
  - Menú elegido (1 vs 2)
  - Franja horaria (4 segmentos de 2 horas)
  - Top 5 peores casos
- **Output**: Análisis detallado en pantalla
- **Mejor para**: Investigación de patrones

### **multiple_corridas.py**
```bash
uv run python multiple_corridas.py
```
- Ejecuta 5 simulaciones independientes (seeds diferentes)
- Calcula: Promedio, min, max, desviación estándar
- Compara variabilidad entre corridas
- **Output**: Tabla comparativa
- **Mejor para**: Validar estabilidad de resultados

### **escenarios.py**
```bash
uv run python escenarios.py
```
- Compara 4 escenarios:
  - 8 mesas
  - 10 mesas (baseline)
  - 12 mesas
  - 15 mesas
- Muestra lado a lado: rechazo %, esperas, etc.
- **Output**: Tabla comparativa de escenarios
- **Mejor para**: Responder "¿Cuántas mesas necesito?"

### **interactivo.py**
```bash
uv run python interactivo.py
```
- Interfaz interactiva (sin tocar código)
- Pregunta por cada parámetro
- Ejecuta simulación con esos valores
- Genera CSV con nombre custom
- **Output**: CSV personalizado + resumen
- **Mejor para**: Experimentos sin modificar archivos

### **config.py**
- Configuración centralizada de parámetros
- Define constantes utilizadas por todos los scripts
- Modificable manualmente para cambios globales
- **Contiene**: Tiempo, mesas, tiempos, distribuciones

### **pyproject.toml**
- Configuración de uv (package manager)
- Define dependencias (actualmente ninguna)
- Versión de Python requerida (3.11+)

---

## 🏗️ Código Fuente - src/restaurante/

### **core/** - Núcleo de la Simulación

#### **evento.py**
- Clase abstracta `Evento`
- Base para todos los eventos
- Método `ejecutar(simulacion)` que retorna nuevos eventos
- Implementa `__lt__` para heapq (ordenamiento por timestamp)

#### **estado.py**
- Enums: `EstadoMozo`, `EstadoCocinero`, `EstadoGrupo`, `EstadoMesa`
- Constantes de la simulación:
  - CANTIDAD_MESAS = 10
  - INTERVALO_LLEGADAS = 10 minutos
  - TIEMPOS_PREPARACION = {1: 10, 2: 15}
  - TIEMPO_CONSUMO_MEDIA = 60, DESVIO = 20

#### **simulacion.py**
- Clase `Simulacion` (orquestrador central)
- Mantiene:
  - Reloj (`clock`)
  - Cola de eventos (`event_queue` = heapq)
  - Infraestructura (mesas, mozo, cocinero)
  - Colas (espera mesa, grupos por atender, etc.)
  - Estadísticas
- Método `simular()`: Loop principal
- Método `generar_reporte()`: Output CSV y resumen

#### **__init__.py**
- Exporta: Evento, EstadoMozo, EstadoCocinero, Simulacion, etc.

---

### **entities/** - Entidades Física

#### **grupo.py**
- Clase `Grupo`: Representa un grupo de clientes
- Atributos:
  - id, tamaño (2 o 4), menú (1 o 2)
  - estado (máquina de estados)
  - timestamps (llegada, sentado, pedido, comida, consumo)
  - referencia a mesa actual

#### **mesa.py**
- Clase `Mesa`: Representa una mesa física
- Estados: LIBRE, OCUPADA
- Métodos: `ocupar()`, `liberar()`, `está_libre()`

#### **mozo.py**
- Clase `Mozo`: Máquina de estados
- Estados: LIBRE, TOMANDO_PEDIDO, ENTREGANDO_COMIDA
- Métodos: `ocupar_tomando_pedido()`, `ocupar_entregando_comida()`, `liberar()`
- Trackea: `timestamp_libre_en` para conocer cuándo termina tarea actual

#### **cocinero.py**
- Clase `Cocinero`: Máquina de estados
- Estados: LIBRE, COCINANDO
- Métodos: `ocupar_cocinando()`, `liberar()`
- Similar a Mozo

#### **pedido.py**
- Clase `Pedido`: Representa un pedido en la cocina
- Atributos: id, grupo, menú
- Usado en colas: cola_pedidos_por_preparar, cola_comidas_preparadas

#### **__init__.py**
- Exporta: Grupo, Mesa, Mozo, Cocinero, Pedido

---

### **events/** - Los 5 Eventos Principales

#### **llegada_grupo.py** - `LlegadaGrupo`
- Se dispara cada 10 minutos (INTERVALO_LLEGADAS)
- Lógica:
  1. Crear grupo aleatorio (tamaño 2/4, menú 1/2)
  2. Buscar mesa libre
  3. Si mesa libre: asignar, generar PedidoTomado si mozo libre
  4. Si no hay mesa: encolar en cola_espera_mesa (máx 1)
  5. Si cola no vacía: rechazar grupo
  6. Agendar próxima LlegadaGrupo (t + 10 min)
- Retorna: [ProximaLlegada, opcionalmente PedidoTomado]

#### **pedido_tomado.py** - `PedidoTomado`
- Se dispara cuando mozo termina de tomar pedido
- Lógica:
  1. Grupo pasa a ESPERANDO_COMIDA
  2. Crear Pedido
  3. Si cocinero libre: ocupar, generar ComidaPreparada
  4. Si cocinero ocupado: encolar en cola_pedidos_por_preparar
  5. Mozo revisa colas (PRIORIDAD: grupos > comidas)
  6. Liberar mozo si ambas colas vacías
- Retorna: [OpcionalesPedidoTomado, ComidaPreparada]

#### **comida_preparada.py** - `ComidaPreparada`
- Se dispara cuando cocinero termina de preparar
- Lógica:
  1. Si mozo libre: generar PedidoEntregado
  2. Si mozo ocupado: encolar en cola_comidas_preparadas
  3. Cocinero revisa cola_pedidos_por_preparar
  4. Tomar siguiente o liberar
- Retorna: [OpcionalesPedidoEntregado, OpcionalesComidaPreparada]

#### **pedido_entregado.py** - `PedidoEntregado`
- Se dispara cuando mozo termina de entregar
- Lógica:
  1. Grupo pasa a COMIENDO
  2. Generar ComidaConsumida (timestamp = ahora + N(60, 20))
  3. Mozo revisa colas (PRIORIDAD: grupos > comidas)
- Retorna: [ComidaConsumida, OpcionalesPedidoTomado, OpcionalesPedidoEntregado]

#### **comida_consumida.py** - `ComidaConsumida`
- Se dispara cuando grupo termina de comer
- Lógica:
  1. Mesa se libera
  2. Grupo pasa a IDO (registrar estadísticas)
  3. Revisar cola_espera_mesa
  4. Si hay grupo esperando: sentarlo
  5. Si mozo libre: tomar pedido; sino encolar
- Retorna: [OpcionalesPedidoTomado]

#### **__init__.py**
- Exporta todos los 5 eventos

---

### **stats/** - Estadísticas y CSV

#### **estadisticas.py**
- Clase `Estadisticas`: Colector de datos
- Métodos:
  - `registrar_grupo_atendido(grupo)`: Iniciar registro
  - `registrar_grupo_rechazado()`: Contar rechazado
  - `registrar_grupo_completo(grupo)`: Finalizar registro con timestamps
  - `calcular_metricas(tiempo_total)`: Calcula promedios, máximos, %
  - `generar_csv(ruta)`: Escribe CSV con todas las columnas
  - `imprimir_resumen()`: Imprime tabla de resumen en pantalla
- Atributos:
  - grupos_atendidos, grupos_rechazados
  - grupos_data (lista de dicts con timeline de cada grupo)

#### **__init__.py**
- Exporta: Estadisticas

---

## 📊 Output Generado

### **grupos.csv**
- Generado por: `main.py`, `analizar.py`, `interactivo.py`
- Columnas:
  - grupo_id, tamaño, menú
  - timestamp_llegada, timestamp_sentado
  - timestamp_pedido_tomado, timestamp_comida_entregada
  - timestamp_comida_consumida
  - espera_mesa, espera_comida, tiempo_total
- Filas: Uno por grupo atendido (~35 grupos en 8 horas)
- Formato: CSV estándar (Excel-compatible)

### Consola (Resumen)
- Total de grupos (llegadas, atendidos, rechazados, %)
- Tiempos de espera (mesa, comida, total)
- Máximos observados

---

## 🔄 Flujo de Datos

```
Simulacion.simular()
    ↓
Inicializar: mesas, mozo, cocinero, colas
    ↓
Agendar: LlegadaGrupo(t=0)
    ↓
LOOP:
  Extraer evento mín timestamp
  ↓
  Avanzar reloj
  ↓
  Evento.ejecutar(sim) → nuevos_eventos
  ↓
  Agendar nuevos_eventos (si t ≤ tiempo_límite)
    ↓
    (vuelve al LOOP)
    
Cuando event_queue vacía:
    ↓
Generar CSV + Resumen
```

---

## 📞 Mapa de Dependencias

```
main.py → Simulacion → Restaurante (core/simulacion.py)
                    ↓
                  Eventos (events/*.py)
                    ↓
                  Entidades (entities/*.py)
                    ↓
                  Estados (core/estado.py)
                    ↓
                  Estadísticas (stats/estadisticas.py)
                    ↓
                  CSV

analizar.py → CSV (lee grupos.csv)

multiple_corridas.py → Simulacion (ejecuta N veces)

escenarios.py → Simulacion (con parámetros diferentes)

interactivo.py → Usuario → Parámetros → Simulacion
```

---

## 🎯 Matriz de Qué Archivo Usar

| Tarea | Archivo | Comando |
|-------|---------|---------|
| Primera vez | INSTRUCCIONES_SETUP.txt | (leer) |
| Simular rápido | main.py | `uv run python main.py` |
| Analizar CSV | analizar.py | `uv run python analizar.py` |
| Múltiples corridas | multiple_corridas.py | `uv run python multiple_corridas.py` |
| Comparar escenarios | escenarios.py | `uv run python escenarios.py` |
| Parámetros custom | interactivo.py | `uv run python interactivo.py` |
| Cambiar config global | config.py | (editar) |
| Ver arquitectura | README.md | (leer) |
| Entender eventos | events/*.py | (leer código) |
| Entender entidades | entities/*.py | (leer código) |

---

## 📈 Tamaño de Archivos (Estimado)

```
main.py                      ~500 bytes
analizar.py                  ~5 KB
multiple_corridas.py         ~4 KB
escenarios.py                ~4 KB
interactivo.py               ~5 KB
config.py                    ~2 KB

core/evento.py               ~2 KB
core/estado.py               ~2 KB
core/simulacion.py           ~4 KB

entities/*.py (5 files)      ~5 KB
events/*.py (5 files)        ~15 KB
stats/estadisticas.py        ~10 KB

TOTAL CÓDIGO:                ~60 KB
TOTAL CON DOCS:              ~80 KB
CSV (ejemplo):               ~3 KB
```

---

## ✅ Checklist de Lectura Recomendada

1. [ ] INSTRUCCIONES_SETUP.txt - Configurar ambiente
2. [ ] main.py + ejecutar - Primer simulación
3. [ ] grupos.csv - Ver output
4. [ ] analizar.py + ejecutar - Entender datos
5. [ ] README.md - Arquitectura general
6. [ ] core/evento.py - Entiender base de eventos
7. [ ] core/simulacion.py - Loop principal
8. [ ] events/llegada_grupo.py - Ejemplo de evento
9. [ ] entities/grupo.py - Ejemplo de entidad
10. [ ] QUICK_COMMANDS.md - Próximos pasos

---

**¡Listo para explorar! 🍽️**