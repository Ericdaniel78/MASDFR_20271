# Práctica 2 — Pricing diferenciado de tu ramo (GLM)

**Matemáticas Actuariales para Seguro de Daños, Fianzas y Reaseguro** · Facultad de Ciencias, UNAM

Segundo entregable del proyecto. En la Práctica 1 calcularon una **prima única** para toda la cartera. Ahora
dan el paso que faltaba: una **prima pura diferenciada por perfil de riesgo**, con **Modelos Lineales
Generalizados (GLM)**. Es lo de las Sesiones 14 y 15, aplicado a *sus* datos.

---

## 1. Contexto y objetivo

Su cartera trae **factores de riesgo** que en la Práctica 1 **no tocaron** (lo dijimos: "existen pero no se
usan todavía"). Hoy los aprovechan: en vez de una sola frecuencia y una sola severidad para todos, van a
modelar **una por perfil**, y con eso cotizar a cada asegurado según su riesgo.

Al terminar tendrán, para su ramo:

- un **GLM de frecuencia** (con la exposición como offset) y sus **relatividades**,
- un **GLM de severidad**, eligiendo la distribución con criterio,
- la **prima pura diferenciada** `frecuencia(perfil) × severidad(perfil)` para cualquier perfil,
- y una lectura de **qué factores mueven el precio** y cuánto se diferencia frente a la prima única de la
  Práctica 1.

Esto alimenta la **nota técnica** del producto (la tarifa).

> **Por qué importa:** una prima única cobra lo mismo a un perfil de bajo y de alto riesgo — es injusta y
> poco competitiva. El GLM reparte la prima según el riesgo, y cotiza incluso perfiles que la cartera casi
> no tiene (interpola), algo que un promedio por segmento no puede.

---

## 2. Los datos

La misma cartera de siempre, en su carpeta del repo:

```python
import pandas as pd
df = pd.read_parquet("entregas/equipo_XX/inputs/cartera.parquet")
```

Ahora sí usan los **factores de riesgo de su ramo** (ver el **diccionario de datos**). Cada ramo tiene los
suyos; por ejemplo:

- **Automóviles:** `edad_conductor`, `sexo`, `antiguedad_vehiculo`, `tipo_vehiculo`, `uso`, `zona`.
- **Incendio:** `tipo_inmueble`, `material_construccion`, `uso_inmueble`, `giro`, `medidas_proteccion`, `antiguedad_inmueble`, `zona`.
- **Crédito:** `monto_credito`, `plazo_meses`, `calificacion_deudor`, `sector`, `tipo_credito`. *(y así cada ramo — consulten el diccionario).*

Más las que ya conocen: `exposicion`, `num_siniestros`, `monto_promedio_siniestro` (severidad ground-up),
`deducible`, `suma_asegurada`, `coaseguro`.

> **Variables continuas:** las que lo sean (edad, antigüedad, montos) conviene **agruparlas en bandas** antes
> de meterlas al GLM, como se hace en la tarificación real. Justifiquen sus cortes.

---

## 3. Lo que deben hacer

### a) Preparar los factores
Elijan los factores de riesgo de su ramo que van a usar y prepárenlos: **bandas** para las continuas,
categóricas tal cual. Digan **qué factores incluyeron y por qué** (y cuáles dejaron fuera).

### b) GLM de frecuencia
- Ajusten un **GLM de frecuencia** sobre `num_siniestros`, con la **exposición como offset** (`log(exposición)`)
  y **liga logarítmica**.
- **Diagnostiquen la dispersión** (Pearson χ²/gl): si hay sobredispersión, comparen **Poisson vs binomial
  negativa** y elijan con criterio (AIC/devianza). No asuman Poisson de entrada.
- Reporten e **interpreten las relatividades** (`e^β` = factor por característica). ¿Qué perfil tiene más
  frecuencia?

### c) GLM de severidad
- Modelen la severidad (`monto_promedio_siniestro`, **filtrando `num_siniestros > 0`**).
- **Comparen varias distribuciones** candidatas (Gamma, Inversa Gaussiana, lognormal, Weibull) y **elijan con
  criterio**: AIC/BIC **y** diagnósticos (QQ-plots, comportamiento de la **cola**). Recuerden qué sí y qué no
  pertenece a la familia exponencial, y cómo se ajusta cada una (la lognormal como Normal sobre `log X`, con
  corrección de sesgo; Weibull por MLE).
- Ajusten el GLM de severidad con la distribución elegida (de la familia exponencial), **ponderado por el
  número de siniestros** (`freq_weights`), y reporten sus **relatividades**.

### d) La prima pura diferenciada
- Combinen: **prima pura(perfil) = frecuencia(perfil) × severidad(perfil)**.
- Construyan una **tabla de al menos 4 perfiles** representativos (de bajo a alto riesgo) con su prima.
- **Comparen con la prima única** de la Práctica 1: ¿cuánto separa el GLM entre el perfil más barato y el más
  caro? ¿La diferenciación viene de la frecuencia, de la severidad, o de ambas?

### e) (Opcional, suma) De prima pura a tarifa
Si quieren cerrar el ciclo, apliquen sus **recargos** (los de su tarea de investigación: comisiones, gastos,
margen) para pasar de prima pura diferenciada a **prima de tarifa** por perfil.

### f) Conclusiones
¿Qué factores mueven más el precio en su ramo? ¿Tiene sentido actuarial (p. ej., jóvenes más frecuencia)?
¿Qué implicaciones tiene para su producto y su nota técnica?

---

## 4. Entregable y formato

- Un notebook: `entregas/equipo_XX/practica2/practica2_equipoXX.ipynb`.
- Debe **correr de principio a fin** sin errores, ordenado y comentado, con **conclusiones** claras en cada
  apartado.
- Se entrega por **Pull Request**, siguiendo la *Guía de entrega* (fork → rama `entrega-practica2` → commit →
  push → PR titulado `Equipo XX — Práctica 2`).

> **Apóyense en la solución de ejemplo** (`solucion_practica2_autos.ipynb`), hecha con la cartera del profesor
> (ramo autos). Es la **guía del camino**, no la respuesta de su ramo: sus factores, su distribución y sus
> relatividades serán distintos, y eso es parte de lo que se evalúa.

---

## 5. Cómo se evalúa

Con la **rúbrica de prácticas** (sobre 100). Para esta práctica, el peso carga un poco más en la
**justificación**, porque elegir la distribución de severidad y leer las relatividades *es* el trabajo:

| Criterio | Peso | Qué miramos aquí |
|---|---:|---|
| **Correctitud técnica** | 35 % | Offset bien puesto, diagnóstico de dispersión, selección de severidad con AIC **y** cola, GLM bien ajustado, prima diferenciada correcta. |
| **Justificación y criterio actuarial** | 25 % | Por qué esos factores, por qué esa distribución, lectura de las relatividades y de la diferenciación. **Pesa más que en la Práctica 1.** |
| **Código reproducible** | 15 % | Corre completo, ordenado y comentado. |
| **Entrega correcta** | 15 % | PR en tiempo, estructura y título correctos. |
| **Orden y presentación** | 10 % | Legible, con conclusiones que respondan a lo que se pidió. |
| **Total** | **100 %** | |

Cada criterio se califica en tres niveles — **Destacado** (100 % del peso), **Satisfactorio** (70 %),
**Insuficiente** (30 %, o 0 si no se entregó) — como en la rúbrica general. Buena parte de la nota está en
**justificar** las decisiones, no solo en correr código.

**Qué distingue una entrega *Destacada*:** no asumir Poisson ni Gamma "de cajón" (diagnosticar y comparar),
interpretar las relatividades en términos del ramo, y conectar la diferenciación con el producto — no solo
pegar las salidas del modelo.

---

## 6. Lo que viene

Con la prima diferenciada lista, el siguiente entregable cambia de tema: **reservas**. En la próxima práctica
usarán un dataset a nivel siniestro para estimar el **IBNR** (triángulo + Chain-Ladder + Bornhuetter-Ferguson),
y ahí **el esperado que calcularon hoy vuelve a aparecer**: será uno de los *a priori* de Bornhuetter-Ferguson.
Guarden bien sus resultados de esta práctica.
