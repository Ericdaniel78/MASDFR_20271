# Nota técnica individual — cierre del curso (opcional)

**Matemáticas Actuariales para Seguro de Daños, Fianzas y Reaseguro** · Facultad de Ciencias, UNAM

Actividad **individual y opcional** para cerrar el curso. Se construye **en clase, de forma guiada**
(miércoles, jueves y viernes), y cada quien arma la **suya**. Es la integración de todo el bloque de
pricing: toman el producto de su ramo y lo documentan como lo haría el área actuarial de una aseguradora.

> **Tienen una nota técnica modelo** (`nota_tecnica_modelo_autos`) que muestra, sobre el ramo de autos, las
> **dos rutas** descritas abajo. Úsenla como referencia de forma, rigor y contenido; hagan la suya con **su**
> ramo.

---

## 1. Para qué es y cómo cuenta

Es **opcional**: la calificación base (85% prácticas/tareas + 15% tareitas) ya está cerrada. Quien no la
haga **no se ve afectado**; esto **solo suma**, nunca baja. Hay **dos niveles**, y cada quien elige hasta
dónde llegar:

| Nivel | Qué entregan | Suma al promedio final |
|---|---|---:|
| **Ruta base — modelo agregado** | La nota técnica con el **modelo agregado**: una distribución de frecuencia, una de severidad, **prima única**, recargos y prima de tarifa. Es **lo que ya hicieron en la Práctica 1**, documentado con rigor. | **+1 punto** |
| **Ruta avanzada — modelo diferenciado (GLM)** | Lo anterior **más** el **modelo diferenciado por GLM**: frecuencia y severidad por perfil y **tarifa diferenciada**, construido **y explicado**. | **+2 puntos** |

El máximo es **+2 puntos** (quien hace el GLM). No se acumulan: la ruta avanzada ya incluye a la base. Está
pensado para quien **quiera subir o recuperar** promedio con un entregable que, además, es el corazón de la
nota técnica real de un producto.

---

## 2. Qué es una nota técnica

Es el **documento que justifica técnicamente el precio** de un producto de seguros — lo que, en México, una
aseguradora registra ante la **CNSF** antes de vender. No es "correr un modelo": es **explicar y sustentar**
cada decisión (datos, supuestos, distribuciones, recargos) para que un tercero pueda revisarla.

En este curso documentan **la tarificación** de su producto: de la cartera a la **prima de tarifa**, ya sea
**única** (ruta base) o **diferenciada por perfil** (ruta avanzada).

---

## 3. Estructura de la nota técnica

El documento tiene las mismas **secciones** en las dos rutas; lo que cambia es **cómo se calcula la prima**
(secciones 3 a 5). Las secciones marcadas **[+2]** son las que distinguen la ruta avanzada.

1. **Descripción del producto y coberturas** — qué asegura, en qué ramo, qué cubre y qué **no** (exclusiones).
2. **Bases de datos y supuestos** — qué cartera usaron, periodo de observación, **exposición en años-póliza**,
   variables elegidas y supuestos (ground-up, vigencia).
3. **Modelo de frecuencia**
   - *Ruta base:* una distribución de frecuencia para toda la cartera; **diagnóstico de dispersión**
     (Poisson vs binomial negativa); frecuencia agregada.
   - **[+2]** *Ruta avanzada:* **GLM de frecuencia** con la exposición como offset; **relatividades** por factor.
4. **Modelo de severidad**
   - *Ruta base:* una distribución de severidad, **seleccionada con criterio** (AIC y cola); severidad media.
   - **[+2]** *Ruta avanzada:* **GLM de severidad**; relatividades (p. ej. por tipo de vehículo).
5. **Prima pura**
   - *Ruta base:* **prima única** = frecuencia × severidad.
   - **[+2]** *Ruta avanzada:* **prima pura diferenciada** = frecuencia(perfil) × severidad(perfil); tabla de perfiles.
6. **Recargos y prima de tarifa** — comisiones, gastos y margen como **rangos justificados** (de su tarea de
   investigación); de prima pura a prima de tarifa.
7. **Resultados y tarifa final** — la tarifa del producto y su lectura (única, o por perfil en la ruta avanzada).
8. **Consideraciones y limitaciones** — supuestos fuertes, qué mejorarían con más datos, riesgos del modelo.

---

## 4. Cómo avanzar (clase guiada — qué sale de cada día)

Lo construimos juntos en tres sesiones. El arco es el mismo para las dos rutas: **en cada paso de precio hay
una versión agregada (ruta base, +1) y una versión por GLM (ruta avanzada, +2)**. Quien va por el +1 hace la
versión agregada; quien va por el +2 construye el GLM sobre la misma estructura. **Al final de cada clase
deberían salir con lo siguiente** — si faltan a una, este es el mapa para ponerse al día.

### 🟦 Miércoles — Fundamento, datos y frecuencia → *Secciones 1, 2 y 3*
- Definir el **producto y las coberturas** de su ramo (sección 1).
- Dejar listas las **bases y supuestos**: cartera, periodo, **exposición en años-póliza**, variables (sección 2).
- **Frecuencia** (sección 3): el **diagnóstico de dispersión** y la **frecuencia agregada** (base, +1); y el
  salto al **GLM de frecuencia** con relatividades (avanzada, +2).
- **Checklist:** ☐ producto y coberturas ☐ datos y supuestos ☐ frecuencia agregada (y, para +2, GLM de frecuencia).

### 🟧 Jueves — Severidad y prima → *Secciones 4, 5 y 6*
- **Severidad** (sección 4): comparar distribuciones y **elegir con criterio**; severidad agregada (base) y,
  para +2, **GLM de severidad** con relatividades.
- **Prima pura** (sección 5): **única** (base) o **diferenciada por perfil** (avanzada), y su lectura.
- **Recargos** (sección 6): rangos justificados → prima de tarifa.
- **Checklist:** ☐ distribución de severidad elegida ☐ prima (única o diferenciada) ☐ recargos aplicados.

### 🟩 Viernes — Tarifa, cierre y documento → *Secciones 7 y 8 + redacción*
- Armar **resultados y tarifa final** (sección 7) y **consideraciones/limitaciones** (sección 8).
- Pasar todo a **documento**: redacción clara, supuestos explícitos, **rangos no puntos**, formato apto para
  lectura regulatoria.
- **Checklist:** ☐ tarifa final ☐ limitaciones ☐ documento ensamblado y revisado.

---

## 5. Con qué cuentan (material de apoyo)

Ya tienen casi todo lo necesario; esta actividad lo **integra y documenta**:

- **Nota técnica modelo** (`nota_tecnica_modelo_autos`) — el documento de referencia, con las **dos rutas**
  resueltas sobre autos.
- **Su Práctica 1** — el modelo agregado y la prima única: es **directamente la ruta base (+1)**.
- **Solución de ejemplo de la Práctica 2** (`solucion_practica2_autos.ipynb`) — el recorrido técnico del
  **GLM** (frecuencia y severidad, selección, prima diferenciada): la **guía de la ruta avanzada (+2)**.
- **Su tarea de investigación de recargos** — los rangos de comisiones, gastos y margen (sección 6).
- **La guía de ramos (Sesión 6)** y el **diccionario de datos** — para el producto, las coberturas y los factores.

---

## 6. Entregable y formato

- La **nota técnica** como **documento** (PDF o Word), con las 8 secciones, redactada y presentable.
- Un **anexo reproducible**: el **notebook** que respalda los números (debe correr de principio a fin).
- Entrega **individual** por **Google Classroom**. Fecha límite: **[definir]**.

> Es individual, pero **se apoya en el trabajo que ya hicieron en su equipo** (su ramo, su cartera, su P1):
> no parten de cero. Lo que se evalúa es **su** documentación y **su** criterio.

---

## 7. Cómo se evalúa

El puntaje depende de **qué ruta completan** y de **qué tan bien la sustentan**. No es pegar salidas del
modelo: lo que vale es **justificar**.

### Ruta base — modelo agregado → **+1 punto**
Se otorga el punto cuando la nota técnica está **completa y bien documentada**:

| Qué miramos | Qué esperamos |
|---|---|
| **Producto y datos** | Producto, coberturas y exclusiones definidos; cartera, periodo y **exposición en años-póliza** declarados. |
| **Prima de riesgo** | Frecuencia con **diagnóstico de dispersión** (no Poisson "de cajón"); severidad **seleccionada con criterio** (AIC/cola); prima única correcta. |
| **Recargos y tarifa** | Recargos como **rangos justificados**; paso a prima de tarifa correcto. |
| **Documento** | Legible, supuestos explícitos, apto para lectura regulatoria; anexo que corre. |

*Entrega incompleta o sin justificación → puntaje parcial o nulo.*

### Ruta avanzada — modelo diferenciado (GLM) → **+2 puntos**
Todo lo anterior **más** el modelo diferenciado, **construido y explicado**:

| Qué miramos | Qué esperamos |
|---|---|
| **GLM de frecuencia** | Offset de exposición; relatividades **interpretadas** en términos del ramo. |
| **GLM de severidad** | Distribución elegida con criterio (indicando si es de la **familia exponencial**); relatividades. |
| **Prima diferenciada** | Prima pura y tarifa **por perfil**, con lectura frente a la prima única (antiselección). |
| **Explicación** | El alumno **explica** por qué diferenciar y qué dicen los factores — no solo pega la tabla. |

*El GLM presente pero sin explicación ni justificación no alcanza el segundo punto.*

**Qué distingue una entrega sobresaliente:** diagnosticar en vez de asumir, leer las relatividades en
términos de su ramo, documentar los recargos como rangos con fuente, y escribir un documento que de verdad
se entienda por sí solo. Una nota técnica **honesta sobre sus limitaciones** vale más que una que las esconde.

---

## 8. Dudas frecuentes

- **No fui a una clase, ¿puedo hacerla?** Sí: sigan el mapa de la sección 4, la nota técnica modelo y las
  soluciones de ejemplo. Las dudas las vemos en la siguiente clase.
- **¿Me conviene solo la ruta base?** Si tu tiempo es corto, el **+1** con el modelo agregado ya es un buen
  cierre y lo tienes casi listo de la Práctica 1. El **+2** es para quien quiera construir y explicar el GLM.
- **¿Puedo bajar de calificación?** No. Solo suma.
- **¿Tiene que ser perfecta?** No. Vale el criterio y la justificación.
