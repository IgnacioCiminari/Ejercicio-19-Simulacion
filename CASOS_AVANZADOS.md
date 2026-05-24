# 🔬 Casos de Uso Avanzados - Simulación de Restaurante

## Introducción

Una vez que dominás los comandos básicos, aquí hay **casos de uso reales** que podés experimentar para entender dinámicas de restaurante.

---

## 📊 Caso 1: Optimización de Mesas

**Pregunta**: ¿Cuántas mesas son óptimas para mi restaurante?

### Escenario

Tu restaurante tiene presupuesto para 8-15 mesas. Querés saber:
- ¿Cuál es el mínimo para <10% rechazo?
- ¿A partir de cuántas mesas me sobre capacidad?

### Solución

```bash
uv run python escenarios.py
```

**Output esperado**:

```
Mesas   Atendidos   Rechazados   % Rechazo   Espera Comida (prom)
8       23          6            20.69%      28.36 min
10      35          5            12.50%      38.29 min
12      43          3            6.52%       46.29 min
15      48          0            0.00%       46.29 min
```

**Análisis**:
- Con 8 mesas: **20.7% de rechazo** (alto, malo para imagen)
- Con 12 mesas: **6.5% de rechazo** (aceptable)
- Con 15 mesas: **0% de rechazo** (perfecto, pero caro)

**Conclusión**: 12 mesas es el "sweet spot" para tu presupuesto.

---

## ⏰ Caso 2: Análisis de Horarios Pico

**Pregunta**: ¿En qué franja horaria hay más presión?

### Solución

```bash
uv run python main.py
uv run python analizar.py
```

En `analizar.py`, mira la sección **"ANÁLISIS TEMPORAL"**:

```
00-02h (0-120 min):    Grupos llegados: 12, Espera comida: 27.25 min
02-04h (120-240 min):  Grupos llegados: 9,  Espera comida: 38.78 min
04-06h (240-360 min):  Grupos llegados: 11, Espera comida: 49.93 min
06-08h (360-480 min):  Grupos llegados: 2,  Espera comida: 0.00 min
```

**Insight**:
- Primeras 2 horas: Bajo flujo, baja espera
- Horas 2-4: Moderado, espera sube
- **Horas 4-6: PICO**, 49.93 min de espera ⚠️

**Acción**: Refuerzo en cocinero o mozo durante horas 4-6.

---

## 👥 Caso 3: Comparar Comportamiento por Tamaño

**Pregunta**: ¿Grupos grandes generan más espera?

### Solución

```bash
uv run python main.py
uv run python analizar.py
```

Mira la sección **"ANÁLISIS POR TAMAÑO DE GRUPO"**:

```
Grupos de 2 personas:
  Cantidad: 17
  Tiempo promedio en sistema: 95.43 min
  Espera de comida promedio: 33.81 min

Grupos de 4 personas:
  Cantidad: 18
  Tiempo promedio en sistema: 111.65 min
  Espera de comida promedio: 42.77 min
```

**Insight**:
- Grupos de 2: **95 minutos** total (toma pedido más rápido: 2 min)
- Grupos de 4: **111 minutos** total (toma pedido más lento: 4 min)
- **Diferencia**: ~16 minutos más para grupos grandes

**Acción**: Priorizar pequeños grupos en horarios pico.

---

## 🍽️ Caso 4: Impacto de Velocidad de Preparación

**Pregunta**: ¿Qué pasa si aceleramos la cocina?

### Escenario Actual (Baseline)

```
Menú 1: 10 minutos
Menú 2: 15 minutos
```

Resultado: Espera comida = 38 minutos

### Escenario Mejorado

Edita `config.py`:

```python
TIEMPOS_PREPARACION = {
    1: 7,    # ← Menú 1 más rápido (10 → 7)
    2: 12,   # ← Menú 2 más rápido (15 → 12)
}
```

Ejecuta:

```bash
uv run python interactivo.py
# O edita config.py y luego:
uv run python main.py
```

### Resultado

Espera comida cae de **38 min a ~30 min** (20% mejora)

**Conclusión**: Automatizar cocina o agregar equipo = gran ROI

---

## 📈 Caso 5: Múltiples Corridas - Validar Robustez

**Pregunta**: ¿Los resultados son estables o varían mucho?

### Solución

```bash
uv run python multiple_corridas.py
```

**Output**:

```
Atendidos por corrida:
  Promedio: 32.6
  Min: 26, Max: 35

Espera de comida promedio:
  Promedio de promedios: 44.12
  Desviación estándar: 4.84

Tiempo total en sistema:
  Promedio: 103.80
  Desviación estándar: 5.37
```

**Análisis**:
- Atendidos varían de 26 a 35 (35% variación)
- Espera: ±4.84 minutos de variación (estable)
- Tiempo total: ±5.37 minutos (muy estable)

**Conclusión**: Resultados son **robustos**. Las métricas principales no varían mucho.

---

## 🎯 Caso 6: Experimento Custom - Simulación "Almuerzo"

**Pregunta**: ¿Cómo simulo un almuerzo concentrado (1 hora)?

### Configuración Custom

```bash
uv run python interactivo.py
```

Cuando pregunta:

```
Tiempo de simulación (minutos) [480]: 60
Cantidad de mesas [10]: 10
Intervalo entre llegadas (minutos) [10]: 5    ← Más frecuente!
Tiempo preparación menú 1 (minutos) [10]: 10
Tiempo preparación menú 2 (minutos) [15]: 15
Tiempo promedio de consumo (minutos) [60.0]: 45    ← Menos tiempo comiendo
Desviación estándar de consumo (minutos) [20.0]: 10
Seed para RNG (para reproducibilidad) [42]: 42
```

### Resultado

Con llegadas cada **5 minutos** en 60 minutos:
- ~12 grupos llegan
- Espera se triplica vs baseline
- Mozo y cocinero al límite

**Insight**: Necesitarías 15+ mesas para manejar almuerzo sin rechazo.

---

## 📊 Caso 7: Comparación Menúes

**Pregunta**: ¿El menú 1 (rápido) se elige más? ¿Impacta espera?

### Solución

Ejecuta varias veces y analiza:

```bash
uv run python analizar.py
```

Sección **"ANÁLISIS POR MENÚ ELEGIDO"**:

```
Menú 1 (10 min):
  Cantidad pedidos: 26
  Espera de comida promedio: 38.10 min

Menú 2 (15 min):
  Cantidad pedidos: 9
  Espera de comida promedio: 38.78 min
```

**Insight**:
- Menú 1: 74% de pedidos (es más rápido, la gente lo elige más)
- Espera casi igual (porque depende del mozo/cocinero, no del menú)

**Acción**: Promover menú 1 en horarios pico.

---

## 🔄 Caso 8: Validación de Lógica

**Pregunta**: ¿La simulación realmente respeta prioridades?

### Verificación Manual

Abre `grupos.csv` y busca un grupo donde:
- El mozo fue el cuello de botella

Ejemplo:
```
Grupo 5: Llegó en t=50, se sentó en t=50 (sin esperar)
         Pedido tomado en t=54 (mozo tardó)
         Comida entregada en t=70 (espera por mozo)
```

**Validación**: ¿El timestamp_comida_entregada es t=72 (70 + 2 de entrega)?

Si sí, la lógica está correcta.

---

## 🚀 Caso 9: Escalabilidad - 1000 Minutos (16+ Horas)

**Pregunta**: ¿Qué pasa con simulaciones más largas?

### Solución

```bash
uv run python interactivo.py
```

Ingresa:
```
Tiempo de simulación (minutos) [480]: 1000
# Resto default
```

**Resultado esperado**: ~83 grupos en lugar de ~40

**Performance**: Debería correr en <2 segundos

**Insight**: La arquitectura event-driven escala bien.

---

## 📉 Caso 10: Peor Caso - Cuando Todo Falla

**Pregunta**: ¿Cuál es el peor escenario realista?

### Configuración

```bash
uv run python interactivo.py
```

Ingresa:
```
Tiempo de simulación (minutos) [480]: 480
Cantidad de mesas [10]: 5              ← Muy pocas!
Intervalo entre llegadas (minutos) [10]: 8  ← Muy frecuente
Tiempo preparación menú 1 (minutos) [10]: 20  ← Lento
Tiempo preparación menú 2 (minutos) [15]: 25
Tiempo promedio de consumo (minutos) [60.0]: 60
Desviación estándar de consumo (minutos) [20.0]: 20
```

### Resultado

Probablemente:
- **>50% rechazo**
- Esperas de **60+ minutos**
- Clientes muy insatisfechos

**Conclusión**: Con 5 mesas es insostenible.

---

## 📋 Checklist de Experimentación

- [ ] Ejecuté `main.py` y entendí el baseline
- [ ] Analicé `grupos.csv` en Excel
- [ ] Corrí `analizar.py` y leí secciones
- [ ] Comparé escenarios con `escenarios.py`
- [ ] Hice múltiples corridas y validé estabilidad
- [ ] Cambié parámetros con `interactivo.py`
- [ ] Traté de explicar por qué cambiaron resultados
- [ ] Encontré el "sweet spot" para mi caso

---

## 🎓 Lecciones Aprendidas

### 1. Cuellos de Botella

El mozo es MÁS crítico que el cocinero en este modelo.
- Mozo: 1 minuto/persona para pedido + 2 minutos/entrega
- Cocinero: 10-15 minutos/plato

**En horarios pico, el mozo se congestiona primero.**

### 2. La Cola Importa

La prioridad del mozo (pedidos antes de entregas) es crucial.

Sin prioridad, los grupos nuevos esperarían DESPUÉS de entregas, causando más rechazo.

### 3. Eficiencia No Es Lineal

Ir de 10 a 12 mesas reduce rechazo de 12.5% a 6.5% (casi mitad).
Ir de 12 a 15 mesas reduce de 6.5% a 0% (elimina completamente).

**ROI decrece**: primeras 2 mesas son más valiosas que las últimas.

### 4. Variabilidad

Con distribución normal de consumo, hay variación.
Pero el promedio es **muy estable** entre corridas.

**Conclusión**: Puedes confiar en promedios.

---

## 🔮 Extensiones Posibles

Si querés experimentar aún más:

### En el código mismo:

1. **Múltiples mozos**: Modificar `Simulacion.__init__()`
   ```python
   self.mozos = [Mozo() for _ in range(2)]  # 2 mozos
   ```

2. **Múltiples cocineros**: Similar

3. **Mesas VIP (prioritarias)**: Agregar tipo de mesa

4. **Descuentos por espera**: Trackear y aplicar

5. **Cierre de cocina**: Generar evento `CierraCocina(t=420)`

Todas estas extensiones son **posibles sin reescribir la arquitectura**.

---

## 📝 Reporte Profesional

Si necesitás presentar resultados:

1. Corre `escenarios.py` y copia la tabla
2. Corre `analizar.py` y copia el resumen
3. Abre `grupos.csv` y filtra por:
   - Grupos rechazados (espera_mesa = NULL)
   - Top esperas (ordena por espera_comida desc)
4. Genera gráfico en Excel: Espera vs Mesas

**Conclusión en slide**:
> "Recomendación: 12 mesas reduce rechazo a <7% manteniendo espera <50 min"

---

## ✅ Conclusión

Con estos **10 casos de uso** ahora podés:

✓ Optimizar infraestructura  
✓ Identificar cuellos de botella  
✓ Validar hipótesis sobre dinámicas de restaurante  
✓ Tomar decisiones basadas en datos  
✓ Presentar resultados profesionalmente  

**La simulación es una herramienta poderosa.** 🚀

¡Disfrutá experimentando! 🍽️