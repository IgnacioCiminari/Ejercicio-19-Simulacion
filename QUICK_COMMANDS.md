# 🚀 Guía Rápida de Comandos

## Setup inicial (una sola vez)

```bash
cd restaurante_sim
uv sync
```

---

## Ejecutar simulaciones

### 1️⃣ Simulación simple (8 horas, 10 mesas)

```bash
uv run python main.py
```

**Output**: 
- `grupos.csv` - Timeline de cada grupo
- Resumen de estadísticas en pantalla

**Tiempo**: ~1 segundo

---

### 2️⃣ Análisis detallado del CSV

```bash
uv run python analizar.py
```

**Muestra**:
- Desglose por tamaño de grupo
- Desglose por menú elegido
- Análisis temporal (franjas de 2 horas)
- Top 5 peores casos

---

### 3️⃣ Múltiples corridas (estadística)

```bash
uv run python multiple_corridas.py
```

**Ejecuta**: 5 simulaciones con seeds diferentes (42-46)

**Calcula**: Promedio, desviación estándar, min/max

**Útil para**: Validar estabilidad de resultados

---

### 4️⃣ Comparación de escenarios

```bash
uv run python escenarios.py
```

**Compara**:
- 10 mesas (baseline)
- 8 mesas (menos)
- 12 mesas (más)
- 15 mesas (mucho más)

**Responde**: "¿Cuántas mesas necesito para X rechazo?"

---

### 5️⃣ Interfaz interactiva

```bash
uv run python interactivo.py
```

**Permite**:
- Cambiar todos los parámetros sin editar código
- Ejecutar una simulación con tus valores
- Generar CSV con nombre custom

**Ejemplo**:
```
Tiempo de simulación (minutos) [480]: 240
Cantidad de mesas [10]: 8
Intervalo entre llegadas (minutos) [10]: 15
...
¿Ejecutar simulación con estos parámetros? (s/n): s
```

---

## Modificar parámetros (para scripts)

### Opción 1: Editar `config.py`

```python
TIEMPO_LIMITE_MINUTOS = 240  # 4 horas en lugar de 8
CANTIDAD_MESAS = 8           # 8 mesas en lugar de 10
```

Luego ejecutar:
```bash
uv run python main.py
```

### Opción 2: Editar `src/restaurante/core/estado.py`

Cambiar constantes directamente en las definiciones.

---

## Flujo típico de análisis

```bash
# 1. Simular
uv run python main.py

# 2. Analizar el CSV
uv run python analizar.py

# 3. ¿Hay demasiados rechazos? Comparar escenarios
uv run python escenarios.py

# 4. ¿Quiero más robustez? Múltiples corridas
uv run python multiple_corridas.py

# 5. ¿Parámetros custom? Interactivo
uv run python interactivo.py
```

---

## Archivos de salida

| Archivo | Contenido | Cuándo |
|---------|-----------|--------|
| `grupos.csv` | Timeline de cada grupo (llegada, esperas, salida) | Siempre |
| `grupos_config_XX.csv` | CSV con seed específico | Con `interactivo.py` |
| (Pantalla) | Resumen + análisis | Siempre |

---

## Tips y Trucos

### Comparar dos configuraciones

```bash
# Config 1: 8 mesas
uv run python interactivo.py  # Elegir 8 mesas, generar grupos_config_42.csv

# Config 2: 12 mesas
uv run python interactivo.py  # Elegir 12 mesas, generar grupos_config_42.csv (mismo seed)

# Luego comparar manualmente los CSVs
```

### Ver cómo cambia con el tiempo de simulación

```bash
# 4 horas
uv run python interactivo.py  # tiempo=240

# 8 horas (default)
uv run python main.py

# 16 horas
uv run python interactivo.py  # tiempo=960
```

### Resetear a defaults

```bash
# Editar config.py de vuelta a valores originales, o simplemente:
uv run python main.py  # Usa defaults automáticamente
```

---

## Debugging

Si algo falla:

1. **Error de import**: Verificar que estés en `restaurante_sim/`
   ```bash
   pwd  # Debe ser .../restaurante_sim
   ```

2. **uv no encontrado**: Instalar uv
   ```bash
   pip install uv  # O descargar de https://docs.astral.sh/uv/
   ```

3. **CSV no se genera**: Verificar permisos de escritura en la carpeta

4. **Resultados inconsistentes**: Es normal (RNG). Usar seed fijo para reproducir.

---

## Preguntas frecuentes

**P: ¿Cómo cambio el número de mesas?**  
R: `uv run python interactivo.py` → ingresar cantidad

**P: ¿Cómo veo datos de un grupo específico?**  
R: Abrir `grupos.csv` con Excel/Calc, filtrar por `grupo_id`

**P: ¿Puedo ejecutar 100 corridas?**  
R: Modificar `multiple_corridas.py` línea `cantidad_corridas=100`

**P: ¿Cómo grafico los datos?**  
R: El CSV es estándar. Usar pandas/matplotlib en un notebook de Jupyter

**P: ¿Se puede paralelizar?**  
R: Sí, en `escenarios.py` o `multiple_corridas.py` con `multiprocessing`

---

## Estructura de la arquitectura

```
Event Queue (min-heap)
    ↓
[LlegadaGrupo(t=0), PedidoTomado(t=4), ...]
    ↓
Loop: Sacar evento, avanzar reloj, ejecutar, generar nuevos eventos
    ↓
Máquinas de estado: Grupo, Mozo, Cocinero
    ↓
Colas: espera mesa, grupos por atender, pedidos por preparar, comidas preparadas
    ↓
CSV + Estadísticas
```

---

¡Disfrutá simulando! 🍽️